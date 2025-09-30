# API Rate Limit Demo (Django + DRF + JWT)

A minimal Django app with a HELLO WORLD page and an authenticated, per-user rate-limited API (5 requests/minute) using Django REST Framework and JWT.

## Quickstart

```bash
python -m venv .venv
.\.venv\Scripts\python -m pip install --upgrade pip
.\.venv\Scripts\python -m pip install django djangorestframework djangorestframework-simplejwt
.\.venv\Scripts\python manage.py migrate
.\.venv\Scripts\python manage.py runserver
```

Open `http://127.0.0.1:8000/`.

## How to use
- Go to `/signup/` to create a user
- Go to `/login/` to obtain a JWT access token (stored in localStorage)
- Back on `/`, click "Call HELLO API" to hit the throttled endpoint
- The 6th call within a minute returns HTTP 429

## Endpoints
- Pages: `/`, `/signup/`, `/login/`
- Auth: `POST /api/token/`, `POST /api/token/refresh/`
- API: `GET /api/hello/` → `{ "message": "HELLO WORLD" }` (requires JWT)

## Config
Throttle is configured in `apirate/settings.py` via DRF:
- `UserRateThrottle` with `user: 5/min`
- JWT auth: `DEFAULT_AUTHENTICATION_CLASSES = JWTAuthentication`
- Default permission: `IsAuthenticated`

## Tests
```bash
.\.venv\Scripts\python manage.py test
```
