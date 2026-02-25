# Civil Engineering Website (Vue frontend + Django backend)

This repository contains a minimal starter for a civil engineering website:

- `backend/` - Django REST API providing sample civil project data
- `frontend/` - Vue 3 (Vite) single-page app that consumes the API

Purpose: quick local dev setup to prototype UI and API for civil engineering projects.

## Quick start (Windows PowerShell)

1. Backend (Python / Django)

```powershell
# create and activate virtual environment
python -m venv .venv; .\.venv\Scripts\Activate.ps1

# install requirements
pip install -r backend/requirements.txt

# run migrations and start server
cd backend; python manage.py migrate; python manage.py runserver
```

By default the backend runs on http://127.0.0.1:8000 and exposes a sample endpoint:

- GET /api/projects/ — returns sample civil engineering projects JSON

2. Frontend (Vue 3 / Vite)

```powershell
cd frontend
npm install
npm run dev
```

Open the dev server URL printed by Vite (usually http://localhost:5173). The frontend fetches data from the Django API.

## Notes

- CORS is enabled for development (all origins). For production, lock this down.
- This is a small starter scaffold; expand models, serializers, auth, and components as needed.
