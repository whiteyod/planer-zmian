# Learning roadmap (delete this file before showing the repo to recruiters, or keep it as a dev log)

Rule: **write the code yourself first**, with the Django/DRF docs open. Then ask Claude Code to *review* it.
If you can't explain a line in an interview, it doesn't go in. Work on a branch per milestone and open a PR.

Already set up for you: project config, custom `User`, JWT auth, Postgres via Docker, pytest + factories,
ruff, CI. Everything below is yours.

## Milestone 0: get oriented (1 evening)
- [ ] Do the official Django tutorial parts 1–4 in a throwaway folder.
- [ ] Read `config/settings.py` top to bottom. For each setting, can you say what it does?
- [ ] `uv run pytest` is green. Read `tests/conftest.py`: what is a fixture, what does `db` do?

## Milestone 1: models, migrations, admin (`feature/models`)
- [ ] Write `Restaurant`, `Employee`, `Shift`, `Availability` in `apps/scheduling/models.py` (spec in the docstring).
- [ ] `makemigrations`, read the generated file, `migrate`. Use `sqlmigrate` to see the raw SQL.
- [ ] Add a `CheckConstraint` (end > start) and an index.
- [ ] Admin: `list_display`, `list_filter`, `search_fields`, one inline.
- [ ] Write **one data migration by hand** (e.g. a default role for existing employees).
- [ ] `NOTES.md`: on_delete choices, and why.

## Milestone 2: REST API (`feature/api`)
- [ ] Do the DRF tutorial parts 1–6 first.
- [ ] `ModelSerializer`s; `validate()` on Shift rejects end <= start.
- [ ] `ModelViewSet`s registered in `apps/scheduling/urls.py`.
- [ ] Custom permission `IsRestaurantManager`: only the manager may create/edit shifts; employees read only.
- [ ] Filtering: `/shifts/?restaurant=1&start__date=2026-12-01`.
- [ ] Queryset scoping: users only see restaurants they belong to.

## Milestone 3: tests (`feature/tests`). Aim for 15–25 tests.
- [ ] Factories for every model in `tests/factories.py`.
- [ ] Model constraint tests (expect `IntegrityError`).
- [ ] Serializer validation tests (`pytest.mark.parametrize`).
- [ ] Permission tests: anonymous 401, wrong user 403/404, manager 201.

## Milestone 4: real business logic + SQL (`feature/suggest`)
- [ ] Endpoint `GET /shifts/{id}/suggestions/`: employees available for that time with **no overlapping shift**.
- [ ] Solve it with the ORM (`Q`, `Exists`, `OuterRef`). Then write the same query in raw SQL.
- [ ] Find and fix an N+1 with `select_related`/`prefetch_related`. Count queries with
      `django_assert_num_queries` in a test.
- [ ] Bonus: prevent overlapping shifts at DB level with Postgres `ExclusionConstraint`.

## Milestone 5: nice-to-haves from the job post (one per day)
- [ ] **Celery + Redis:** send a "shift published" notification asynchronously (email console backend or your Telegram bot).
- [ ] **Stripe test mode:** subscription Checkout + webhook (verify signature!) that sets `Restaurant.is_paid`.
- [ ] Deploy (Render / Fly.io / AWS Lightsail) and put the live link in README.
- [ ] Screenshots/GIF of admin + API in README.

## Interview prep from this repo
- [ ] Explain the request lifecycle using your own code.
- [ ] "Django vs FastAPI": compare with your `shift_manager` FastAPI version.
- [ ] Where you used SOLID / patterns (permission classes, service function for suggestions, strategy for notifications).
