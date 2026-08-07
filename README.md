# Application Name
Application Name : Activity Enrollment System - This is simple app for students to view and sign up for extracurricular activities.
# Mergington High School — Activities API

A small example FastAPI application and static frontend that lets students view and sign up for extracurricular activities. Built as a self-contained learning exercise to demonstrate a minimal Python API with a static JavaScript frontend.

## Stack
- Language(s): Python (FastAPI), JavaScript, HTML, CSS
- Framework / runtime: FastAPI + Uvicorn
- Notable libraries: fastapi, uvicorn, httpx (dev/test examples), watchfiles (dev)

## What’s included
Top-level layout:
```
README.md                 Project README (this file)
LICENSE                   MIT License
requirements.txt          Python dependencies
pytest.ini                pytest config (placeholder)
src/
  app.py                  FastAPI application (entrypoint)
  README.md               App-specific getting started / API docs
  static/
    index.html            Frontend UI
    app.js                Frontend JS (calls API)
    styles.css            Frontend styles
.devcontainer/            Dev container config (optional)
.vscode/                  Editor settings (optional)
```

How it fits together:
- The FastAPI app (src/app.py) exposes a small REST API for activities and serves a static frontend from `/static`.
- The frontend (src/static) fetches `/activities` and posts signups to `/activities/{activity_name}/signup`.
- All data is kept in-memory in `src/app.py` for simplicity — restarting the server resets state.

## Features
- View all available extracurricular activities (name, description, schedule, spots left).
- Sign up a student for an activity (email-based).
- Static single-page frontend demonstrating API usage.

## Installation

Recommended: create and activate a Python virtual environment.

```bash
python -m venv .venv
source .venv/bin/activate   # macOS / Linux
.venv\Scripts\activate      # Windows (PowerShell)

pip install -r requirements.txt
```

requirements.txt includes:
- fastapi
- uvicorn
- httpx
- watchfiles

## Running locally

Start the API with Uvicorn from the repository root:

```bash
# from repository root
uvicorn src.app:app --reload --host 0.0.0.0 --port 8000
```

Then open the frontend:
- Frontend UI: http://localhost:8000/static/index.html
- OpenAPI docs: http://localhost:8000/docs
- ReDoc docs: http://localhost:8000/redoc

Note: the FastAPI app also redirects the root `/` to `/static/index.html`.

## API

- GET /activities
  - Returns a JSON object with all activities and their details.
  - Example:
    ```bash
    curl http://localhost:8000/activities
    ```

- POST /activities/{activity_name}/signup?email=<student_email>
  - Sign up a student (by email) for the specified activity.
  - Example:
    ```bash
    curl -X POST "http://localhost:8000/activities/Chess%20Club/signup?email=student@example.com"
    ```

Behavior:
- If the activity doesn't exist, the API returns 404.
- Signups are appended to the in-memory participants list; there is no persistent storage.

## Data model (in-memory)
- Activities keyed by name:
  - description, schedule, max_participants, participants (list of emails)
- Students are represented by email strings inside activity participants lists.

## Development & testing
- The repo includes a minimal pytest config (`pytest.ini`). Add tests in a `tests/` folder and run:
  ```bash
  pip install -r requirements.txt
  pytest
  ```

- During development, use `--reload` with uvicorn to pick up code changes.

## Contributing
This repository is an exercise/demo. If you want to extend it, suggestions:
- Add persistent storage (SQLite/Postgres).
- Enforce participant limits and return appropriate errors when full.
- Add student profile objects instead of raw emails.
- Add authentication for administrative endpoints (create/update activities).
- Add tests for API endpoints and frontend integration.

To contribute:
1. Fork the repo.
2. Create a feature branch.
3. Open a pull request with a description of your changes.

## License
This project is licensed under the MIT License — see the LICENSE file for details.

---
© 2025 GitHub
