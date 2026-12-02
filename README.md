# HealthInfra — Public Healthcare Infrastructure & Resource Management Platform

A full-stack portfolio prototype for monitoring public healthcare facilities, workforce, inventory and district-level resource indicators.

## Features
- Dashboard with facility, bed, staff and inventory KPIs
- Facility CRUD (create, view, update, delete)
- Healthcare staff records
- Medicine/equipment inventory with stock updates
- Automatic low-stock and expiry alerts
- District-wise analytics and CSV export
- Responsive React interface
- FastAPI REST backend with SQLAlchemy
- SQLite by default; configurable for PostgreSQL

## Tech stack
React + Vite, FastAPI, SQLAlchemy, SQLite/PostgreSQL, Recharts, Lucide React.

## Run the project

### 1. Backend
Open a terminal:

```bash
cd backend
python -m venv .venv
# Windows PowerShell: .venv\\Scripts\\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Backend runs at http://127.0.0.1:8000. API documentation: http://127.0.0.1:8000/docs

### 2. Frontend
Open a second terminal:

```bash
cd frontend
npm install
npm run dev
```

Open the local URL printed by Vite (normally http://localhost:5173).

### 3. Load sample data
Click **Load demo data** in the app. The sample records are fictional and based on example facilities in Odisha. You can also call `POST http://127.0.0.1:8000/api/demo/seed`.

## PostgreSQL configuration
The backend reads `DATABASE_URL`. For PostgreSQL, set it to a SQLAlchemy-compatible URL, for example:

```bash
# PowerShell
$env:DATABASE_URL="postgresql+psycopg://user:password@localhost:5432/healthinfra"

# macOS/Linux
export DATABASE_URL="postgresql+psycopg://user:password@localhost:5432/healthinfra"
```

Install a PostgreSQL driver such as `psycopg[binary]` when using PostgreSQL.

## Project structure

```text
healthinfra/
├── backend/
│   ├── app/
│   │   ├── database.py
│   │   ├── main.py
│   │   ├── models.py
│   │   └── schemas.py
│   └── requirements.txt
└── frontend/
    ├── src/
    │   ├── App.jsx
    │   ├── main.jsx
    │   └── style.css
    ├── index.html
    └── package.json
```

## API endpoints
- `GET /api/dashboard`
- `GET, POST /api/facilities`
- `PUT, DELETE /api/facilities/{id}`
- `GET, POST /api/staff`
- `DELETE /api/staff/{id}`
- `GET, POST /api/inventory`
- `PATCH /api/inventory/{id}/stock`
- `GET /api/alerts`
- `GET /api/analytics/districts`
- `POST /api/demo/seed`

## Important limitations and next steps
This is an interview/portfolio prototype, not an official NHSRC product. It does not connect to government systems and must not be used with real patient data. Before production, implement verified authentication and authorization, audit trails, input/rate limiting, secure secrets management, backups, HTTPS, automated tests, monitoring, and a formal privacy/security review. The current interface is a demo admin workspace and does not yet implement production login.
