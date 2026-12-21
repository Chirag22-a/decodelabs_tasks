"""Browser interface for the project's TF-IDF role recommender."""

import os
from functools import lru_cache

from flask import Flask, jsonify, render_template, request

app = Flask(__name__, static_folder=None)
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"


@lru_cache(maxsize=1)
def catalog_info():
    from recommender import load_catalog, parse_interests

    catalog = load_catalog()
    skills = sorted({s for row in catalog for s in parse_interests(row["skills"])},
                    key=str.casefold)
    descriptions = {row["role"]: row["description"] for row in catalog}
    return catalog, skills, descriptions


@app.get("/")
def home():
    return render_template("index.html", skills=catalog_info()[1])


@app.get("/recommend")
def recommend_roles():
    from recommender import parse_interests, recommend

    raw = request.args.get("skills", "")
    if len(raw) > 800:
        return jsonify(error="Use up to 12 skills, each 50 characters or fewer."), 400
    interests = parse_interests(raw)
    if not 3 <= len(interests) <= 12 or any(len(s) > 50 for s in interests):
        return jsonify(error="Enter 3 to 12 different skills, up to 50 characters each."), 400
    catalog, _, descriptions = catalog_info()
    results = recommend(catalog, interests)
    for item in results:
        item["description"] = descriptions[item["role"]]
    return jsonify(results=results, count=len(catalog))
