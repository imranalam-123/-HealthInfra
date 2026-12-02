# HealthInfra — Public Healthcare Infrastructure & Resource Management Platform

A full-stack portfolio prototype for monitoring public healthcare facilities, workforce, inventory and district-level resource indicators.

## Live deployment

- Frontend (GitHub Pages): https://imranalam-123.github.io/-HealthInfra/
- Backend (Render): https://healthinfra-api-prod.onrender.com
- API health endpoint: https://healthinfra-api-prod.onrender.com/api/health
- Interactive API documentation: https://healthinfra-api-prod.onrender.com/docs

GitHub Actions builds and publishes the React frontend to GitHub Pages. The Vite configuration uses the project base path `/-HealthInfra/`, and the Pages workflow injects `VITE_API_URL` to point the browser app at the Render backend.

The Render FastAPI service reconstructs the committed base64 archive chunks during its build and installs `backend/requirements.txt`.

## Technology

React, Vite, Recharts, Lucide React, FastAPI, SQLAlchemy, Pydantic and SQLite (with configurable database URL).

## Local development

### Backend
```bash
cd backend
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

### Frontend
```bash
cd frontend
npm install
npm run dev
```

For local frontend development, create `frontend/.env` from `.env.example` and set `VITE_API_URL=http://127.0.0.1:8000`.

Use the dashboard's **Load demo data** button to populate synthetic example facilities, staff and inventory.

## Important limitations

This is an independent portfolio prototype, not an official NHSRC or government system. It is not intended for real patient records or clinical decisions. The Render service currently uses SQLite on an ephemeral filesystem, so stored data may reset on restart or redeploy. Use managed PostgreSQL with a compatible SQLAlchemy driver for persistent data.

Before any real-world deployment, add verified authentication and role-based authorization, audit trails, backups, schema migrations, monitoring, secure secrets management, and a formal privacy/security review. Do not enter real patient data into this demonstration.
