# HealthInfra Backend

FastAPI backend for the Public Healthcare Infrastructure & Resource Management Platform.

## Run locally

```bash
cd backend
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

API docs: http://127.0.0.1:8000/docs

The default database is SQLite (`healthinfra.db`) for quick local setup. Set `DATABASE_URL` to a PostgreSQL connection string for deployment.

## Demo data

After starting the API, call `POST http://127.0.0.1:8000/api/demo/seed` once, or use the Seed Demo Data button in the frontend.

## Important scope note

This is a portfolio prototype. It uses fictional demonstration records, has no integration with NHSRC or government systems, and is not intended for real patient or clinical data. Before production use, add verified identity management, stronger authorization, audit retention, backups, security review, and privacy/compliance controls.
