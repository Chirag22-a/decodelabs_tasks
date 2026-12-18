"""Browser interface for the existing DecodeLabs OCR pipeline."""

import base64
import io
import os
import sys
from functools import lru_cache
from threading import BoundedSemaphore

from flask import Flask, jsonify, render_template, request, send_file
from PIL import Image, ImageOps, UnidentifiedImageError

import ocr_reader as ocr

app = Flask(__name__, static_folder=None)
app.config["MAX_CONTENT_LENGTH"] = 4_000_000
ocr.cv2.setNumThreads(1)
slots = BoundedSemaphore(2)

if sys.platform == "linux" and not os.getenv("TESSERACT_CMD"):
    from tesseract_bin import TESSDATA_PREFIX, TESSERACT_PATH

    os.environ.setdefault("TESSDATA_PREFIX", TESSDATA_PREFIX)
    os.environ["TESSERACT_CMD"] = TESSERACT_PATH


@app.get("/")
def home():
    return render_template("index.html")


@app.get("/sample.png")
def sample_image():
    return send_file(ocr.DEFAULT_IMAGE, mimetype="image/png")


def preview(array, ext):
    ok, encoded = ocr.cv2.imencode(ext, array, [ocr.cv2.IMWRITE_JPEG_QUALITY, 85]
                                  if ext == ".jpg" else [])
    if not ok or encoded.nbytes > 1_480_000:
        return None
    kind = "jpeg" if ext == ".jpg" else "png"
    return f"data:image/{kind};base64," + base64.b64encode(encoded).decode("ascii")


def extract(raw, mode):
    with Image.open(io.BytesIO(raw), formats=["PNG", "JPEG", "WEBP"]) as img:
        if img.width * img.height > 18_000_000 or max(img.size) > 12000:
            raise ValueError("Image too large")
        img.thumbnail((2000, 2000))
        rgb = ImageOps.exif_transpose(img).convert("RGBA")
        paper = Image.new("RGB", rgb.size, "white")
        paper.paste(rgb, mask=rgb.getchannel("A"))
        image = ocr.cv2.cvtColor(ocr.np.asarray(paper), ocr.cv2.COLOR_RGB2BGR)
    ocr.configure_tesseract()
    processed = ocr.preprocess_image(image)
    text, data, scores = ocr.recognize_text(processed, mode, timeout=18)
    average = sum(scores) / len(scores) if scores else 0
    annotated = ocr.draw_recognition_boxes(image, data, ocr.DEFAULT_MIN_CONFIDENCE)
    return dict(text=text, words=len(scores), confidence=round(average, 1),
                passed=bool(scores) and average >= ocr.DEFAULT_MIN_CONFIDENCE,
                annotated=preview(annotated, ".jpg"), processed=preview(processed, ".png"))


@lru_cache(maxsize=4)
def example(mode):
    return extract(ocr.DEFAULT_IMAGE.read_bytes(), mode)


@app.errorhandler(413)
def too_large(error):
    return jsonify(error="Choose an image smaller than 4 MB."), 413


@app.route("/recognize", methods=["POST"])
@app.get("/example")
def recognize():
    mode = request.args.get("mode", 6, type=int)
    if mode not in (3, 6, 7, 11):
        return jsonify(error="Select a supported text layout."), 400
    if not slots.acquire(blocking=False):
        return jsonify(error="The scanner is busy. Please try again shortly."), 429
    try:
        if request.method == "GET":
            return jsonify(example(mode))
        if request.mimetype not in ("image/jpeg", "image/png", "image/webp"):
            return jsonify(error="Choose a JPG, PNG or WebP image."), 415
        result = jsonify(extract(request.get_data(cache=False), mode))
        result.headers["Cache-Control"] = "private, no-store"
        return result
    except (Image.DecompressionBombError, UnidentifiedImageError, ValueError, SyntaxError):
        return jsonify(error="Use a valid JPG, PNG or WebP image under 18 megapixels."), 422
    except (OSError, RuntimeError, ocr.cv2.error):
        app.logger.exception("OCR processing failed")
        return jsonify(error="Could not read this image. Try a clear, tightly cropped photo."), 500
    finally:
        slots.release()
