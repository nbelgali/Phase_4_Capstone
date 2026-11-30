# Project Architecture & Coding Standards

## Stack
- Backend: Python FastAPI in `/backend`, runs on `http://localhost:8000`.
- Frontend: React + Vite in `/frontend`, runs on `http://localhost:5173`.

## Frontend Conventions
- Keep all API calls centralized in `frontend/src/api/`.
- Use `import.meta.env.VITE_API_BASE_URL` for the API origin.
- Match request and response payloads strictly to Pydantic schemas in `backend/app/schemas.py`.
- Use functional components, React hooks, and explicit loading/error states for API calls.
- Never hardcode `http://localhost:8000` inside UI components.
- Never commit `.env`; keep environment documentation in `.env.example`.
