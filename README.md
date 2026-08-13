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

## Version 2 Endpoints (adds to Version 1)

| Route | Method | Description |
|---|---|---|
| `/api/data` | GET | Returns a sample JSON status payload |
| `/api/items` | GET | Returns all items |
| `/api/items` | POST | Creates a new item (JSON body: `{"name": "..."}`) |
| `/api/items/<id>` | DELETE | Deletes an item by id |

## Git Workflow

- `main` — stable branch, only updated via merges from `dev` at each version milestone (tagged)
- `dev` — integration branch where feature branches are merged and tested
- `feature/*` — one branch per feature, merged into `dev` via `--no-ff` merges to preserve history

## Versions

- **v1.0** — Home page, about page, dynamic greeting endpoint
- **v2.0** — Adds JSON data endpoint and full CRUD-style items API
