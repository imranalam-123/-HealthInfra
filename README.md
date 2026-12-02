# HealthInfra

Public Healthcare Infrastructure & Resource Management Platform. A full-stack prototype for managing public healthcare facilities, staff, inventory, alerts and district analytics.

## Stack
- Frontend: React, Vite, Recharts, Lucide
- Backend: FastAPI, SQLAlchemy, Pydantic
- Database: SQLite by default; PostgreSQL supported through `DATABASE_URL`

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
API docs: http://127.0.0.1:8000/docs

### Frontend
```bash
cd frontend
npm install
npm run dev
```

## Demo data
Use the dashboard's Load demo data action to populate synthetic sample facilities, staff and inventory. Do not enter real patient data.

## Deployment
A Render Blueprint starting point is included in `render.yaml`. Review it before deploying. For durable production data, provision Render PostgreSQL and set `DATABASE_URL`; SQLite on an ephemeral service filesystem is not durable. Set `CORS_ORIGINS` to the frontend origin and `VITE_API_URL` to the deployed API URL.

## Scope
This is an independent demonstration prototype, not an official NHSRC or government system. It is not intended for real patient records or clinical decisions. Production use requires authentication, authorization, security review, backups, migrations, audit controls and privacy/compliance review.
