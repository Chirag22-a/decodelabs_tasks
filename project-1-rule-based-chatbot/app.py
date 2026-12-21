"""Web interface for the original LogicBot response dictionary."""

from flask import Flask, jsonify, render_template, request

from chatbot import EXIT_COMMANDS, FALLBACK_MESSAGE, RESPONSES, normalize_input

app = Flask(__name__, static_folder=None)
app.config["MAX_CONTENT_LENGTH"] = 8192


@app.get("/")
def home():
    return render_template("index.html")


@app.post("/chat")
def chat():
    data = request.get_json(silent=True)
    message = data.get("message") if isinstance(data, dict) else None
    if not isinstance(message, str) or len(message) > 500:
        return jsonify(error="Send a message of up to 500 characters."), 400
    key = normalize_input(message)
    if not key:
        return jsonify(reply="Please type a message so I can respond.", ended=False)
    if key in EXIT_COMMANDS:
        return jsonify(reply="Goodbye! It was nice chatting with you.", ended=True)
    return jsonify(reply=RESPONSES.get(key, FALLBACK_MESSAGE), ended=False)
