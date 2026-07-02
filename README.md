# SkyCast Weather App

A modern weather dashboard built with FastAPI on the backend and React + TypeScript on the frontend. The app provides live weather conditions, a 5-day forecast, a map view, search history, and favorites.

## Features
- Live current weather lookup by city
- 5-day forecast cards
- Premium glassmorphism-inspired dashboard UI
- Search history and favorites
- Responsive layout for desktop and mobile

## Tech Stack
- Backend: FastAPI, Pydantic, SQLite
- Frontend: React, TypeScript, Vite, Axios, Framer Motion, Recharts, Leaflet

## Run locally

### Backend
```bash
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

### Frontend
```bash
cd frontend
npm install
npm run dev -- --host 127.0.0.1 --port 5173
```

## Preview
Open the frontend at http://127.0.0.1:5173 and the backend API at http://127.0.0.1:8000/docs.
