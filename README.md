# Planer Zmian: shift planner API

Shift scheduling for small restaurants (pizzerias, cafés): restaurants, employees, shifts, availability.
Built with **Django 5.2 + Django REST Framework + PostgreSQL**, tested with **pytest**, runs in **Docker**.

> Status: work in progress. Learning roadmap in [LEARNING.md](LEARNING.md).

## Stack

| Area | Tools |
|---|---|
| Backend | Python 3.12, Django 5.2, DRF, django-filter |
| Auth | JWT (djangorestframework-simplejwt), session auth for the browsable API |
| Database | PostgreSQL 16 |
| Tests / quality | pytest, pytest-django, factory_boy, ruff, GitHub Actions |
| Infra | Docker, Docker Compose, uv |

## Run with Docker

```bash
cp .env.example .env
docker compose up --build
```

API: http://localhost:8000/api/v1/ · Admin: http://localhost:8000/admin/

```bash
docker compose exec web python manage.py createsuperuser
```

## Run locally (without Docker)

```bash
uv sync
cp .env.example .env          # set DATABASE_URL (Postgres, or sqlite:///db.sqlite3 for a quick try)
uv run python manage.py migrate
uv run python manage.py createsuperuser
uv run python manage.py runserver
```

## Tests and linting

```bash
uv run pytest
uv run ruff check . && uv run ruff format --check .
```

## API

| Method | Path | Description |
|---|---|---|
| GET | `/api/v1/health/` | Liveness + DB check (public) |
| POST | `/api/v1/auth/token/` | Get JWT access/refresh tokens |
| POST | `/api/v1/auth/token/refresh/` | Refresh access token |
| … | `/api/v1/restaurants/`, `/api/v1/shifts/` | *coming in milestone 2* |

## Project layout

```
config/            settings, root urls, health view
apps/accounts/     custom User model
apps/scheduling/   restaurants, employees, shifts, availability
tests/             pytest tests + factories
```
