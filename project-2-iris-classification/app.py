"""Serve the Iris project with the same split and model selection as the CLI."""

import math
import os
from functools import lru_cache

from flask import Flask, jsonify, render_template, request

app = Flask(__name__, static_folder=None)
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"


@lru_cache(maxsize=1)
def fit_classifier():
    from iris_classifier import (
        RANDOM_STATE, TEST_SIZE, accuracy_score, choose_k, f1_score,
        load_iris, make_model, train_test_split,
    )

    iris = load_iris()
    train_x, test_x, train_y, test_y = train_test_split(
        iris.data, iris.target, test_size=TEST_SIZE, random_state=RANDOM_STATE,
        shuffle=True, stratify=iris.target,
    )
    k, _ = choose_k(train_x, train_y)
    model = make_model(k).fit(train_x, train_y)
    predictions = model.predict(test_x)
    metrics = {
        "k": k,
        "accuracy": float(accuracy_score(test_y, predictions)),
        "f1": float(f1_score(test_y, predictions, average="macro")),
        "samples": len(iris.data),
    }
    return model, iris.target_names.tolist(), metrics


@app.get("/")
def home():
    return render_template("index.html")


@app.get("/predict")
def predict():
    try:
        values = [float(request.args.get(name, "")) for name in ("sl", "sw", "pl", "pw")]
        if any(not math.isfinite(x) or not 0.1 <= x <= 12 for x in values):
            raise ValueError
    except ValueError:
        return jsonify(error="Enter all four measurements from 0.1 to 12 cm."), 400
    model, species, metrics = fit_classifier()
    label = int(model.predict([values])[0])
    probabilities = model.predict_proba([values])[0]
    votes = {species[int(c)]: round(float(p) * metrics["k"])
             for c, p in zip(model.classes_, probabilities)}
    return jsonify(species=species[label], votes=votes, **metrics)
