# HealthInfra — Public Healthcare Infrastructure & Resource Management Platform

A full-stack portfolio prototype for monitoring public healthcare facilities, workforce, inventory and district-level resource indicators.

## Deployment

- Frontend (Render): https://healthinfra-web.onrender.com
- Frontend (GitHub Pages): https://imranalam-123.github.io/-HealthInfra/
- Backend (Render): https://healthinfra-api-prod.onrender.com
- API health endpoint: https://healthinfra-api-prod.onrender.com/api/health
- Interactive API documentation: https://healthinfra-api-prod.onrender.com/docs

The React frontend is built with Vite and deployed through GitHub Actions. The Vite base path is `/-HealthInfra/`. The Pages workflow sets `VITE_API_URL` to the Render API URL.

The FastAPI backend is deployed on Render. Its build reconstructs the project's source archive chunks stored in this repository, then installs `backend/requirements.txt`.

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

Use the dashboard's **Load demo data** button to populate fictional facility, workforce and inventory records.

## Technology

React, Vite, Recharts, Lucide React, FastAPI, SQLAlchemy, Pydantic and SQLite (configurable with `DATABASE_URL`).

## Important limitations

This is an independent portfolio prototype, not an official NHSRC or government system. It is not intended for real patient records or clinical decisions. The current Render service uses SQLite on an ephemeral filesystem, so stored demo data may reset on restart or redeploy. Use managed PostgreSQL with a compatible SQLAlchemy driver for durable data.

Before real-world use, implement verified authentication and role-based access control, audit trails, backups, schema migrations, monitoring, secure secret management and a formal privacy/security review. Do not enter real patient data into this demonstration.
