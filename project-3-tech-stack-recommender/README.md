# StackMatch · Tech Stack Recommender

**[Open StackMatch live ↗](https://project-3-tech-stack-recommender.vercel.app/)** · [All four projects](../README.md)

StackMatch takes at least three skills or interests and ranks up to three relevant roles from a sample catalog. Each result includes suggested tools and the terms that matched.

The project turns each role's skills, tools, and description into TF-IDF vectors,
then compares the user's interests to each role with cosine similarity. Results
are sorted by similarity from highest to lowest. The catalog is a curated sample
for this assignment, not a live job listing or a guarantee of job suitability.

## Project files

- `recommender.py` - reads interests, scores roles, and prints the top results.
- `raw_skills.csv` - sample role, skill, tool, and description catalog.
- `requirements.txt` - Flask and scikit-learn dependencies.

## Requirements

- Python 3.11 or newer
- The packages listed in `requirements.txt`

## Run on Windows

Open PowerShell in this folder and run:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python recommender.py
```

If PowerShell blocks virtual-environment activation, use:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe recommender.py
```

When asked, enter at least three different comma-separated interests. For example:

```text
Python, Cloud Computing, Automation
```

The program ranks the best three matches and prints each role's skills, suggested
tools, cosine similarity score, and matching terms. If none of the entered terms
appear in the catalog, it lists skills you can try. Keep `raw_skills.csv` beside
`recommender.py` when running the program.

## Dataset columns

`raw_skills.csv` contains `role`, `skills`, `tools`, and `description` columns.
The recommendation engine considers all four fields when building role vectors.
