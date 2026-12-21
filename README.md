# AI & Machine Learning Projects

Four Python apps built during my AI internship at DecodeLabs. Open a live demo in your browser or follow the project links for source code and local setup.

## Live demos

| Project | What you can do | Live demo |
| --- | --- | --- |
| 1. [**LogicBot**](project-1-rule-based-chatbot/README.md) | Ask about AI, machine learning or the bot’s own rules. | [Chat with LogicBot ↗](https://project-1-rule-based-chatbot.vercel.app/) |
| 2. [**IrisLens**](project-2-iris-classification/README.md) | Enter four flower measurements to identify an iris species. | [Identify an iris ↗](https://project-2-iris-classification.vercel.app/) |
| 3. [**StackMatch**](project-3-tech-stack-recommender/README.md) | Choose skills to find matching tech roles and tools. | [Find matching roles ↗](https://project-3-tech-stack-recommender.vercel.app/) |
| 4. [**TextSnap**](project-4-image-text-recognition/README.md) | Extract printed English text from an image and review the confidence scores. | [Extract text ↗](https://project-4-image-text-recognition.vercel.app/) |

## How each app works

- **LogicBot** normalizes each message and looks up a reply in a Python dictionary. Try asking “What is AI?” or “Tell me a joke”.
- **IrisLens** uses a K-nearest neighbors classifier trained on sepal and petal measurements. Try a sample flower and compare the votes for each species.
- **StackMatch** ranks roles from a catalog using TF-IDF and cosine similarity. Try Python, Cloud Computing and Automation together.
- **TextSnap** uses OpenCV to prepare images and Tesseract to recognize text. Try the sample image to see the annotated result.

## Run locally

Start LogicBot in the terminal from the repository root.

```powershell
cd project-1-rule-based-chatbot
py chatbot.py
```

To run any of the four web apps, open its folder and run these commands in a Python 3.12 environment.

```powershell
python -m pip install -r requirements.txt
python -m flask --app app run
```

Open [localhost:5000](http://localhost:5000) in your browser. For TextSnap on Windows, follow the [Tesseract setup instructions](project-4-image-text-recognition/README.md#requirements) first.
