# Flask Application with Git Versioning Workflow

A small Flask web application built to demonstrate REST API endpoints and an
industry-standard Git branching workflow, evolving from **Version 1** to **Version 2**.

## Setup

```bash
pip install -r requirements.txt
python app.py
```

The app runs at `http://127.0.0.1:5000/`.

## Version 1 Endpoints

| Route | Method | Description |
|---|---|---|
| `/` | GET | Welcome / landing page |
| `/about` | GET | Static info page about the project |
| `/api/greet/<name>` | GET | Returns a personalized JSON greeting |

## Git Workflow

- `main` — stable branch, only updated via merges from `dev` at each version milestone (tagged)
- `dev` — integration branch where feature branches are merged and tested
- `feature/*` — one branch per feature, merged into `dev` via `--no-ff` merges to preserve history

## Versions

- **v1.0** — Home page, about page, dynamic greeting endpoint
- **v2.0** — Adds JSON data endpoint and full CRUD-style items API
