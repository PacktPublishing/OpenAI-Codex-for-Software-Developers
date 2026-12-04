# Team Task Triage Board — Repository Map

## Purpose and runtime

This is a small Flask task board backed by SQLite. The application factory configures persistence, initializes SQLAlchemy, registers the task routes, and exposes database initialization (`app/__init__.py`, `create_app`). The book uses Python 3.12.x and declares Flask plus Flask-SQLAlchemy in `pyproject.toml`, which also configures pytest and Ruff.

## Responsibility map

| Path | Responsibility | Evidence |
| --- | --- | --- |
| `app/__init__.py` | application composition and database configuration | `create_app` |
| `app/routes.py` | HTTP inputs, response rendering, redirects, and user messages | `index`, `change_status`, `create_note` |
| `app/services.py` | task queries, validation, mutations, sorting, and counts | `list_tasks`, `add_note`, `update_status`, `dashboard_counts` |
| `app/models.py` | persisted `Task` shape | `Task` |
| `app/templates/` | filters, task display, and update forms | `index.html` filter toolbar and status form, `base.html` count pills |
| `app/seed.py` and `data/` | local database reset and sample records | `init_db`, `data/seed_tasks.json` |
| `tests/` | isolated fixtures and behavioral checks | `conftest.py` fixtures `app` and `client`, `test_tasks.py` |

## Representative flow

This example follows a filtered read. `GET /?status=blocked` enters `index` in `app/routes.py`. It passes the query value to `list_tasks` in `app/services.py`, which filters and sorts `Task` records. The route also calls `dashboard_counts`, which counts tasks across the board. It renders both into `app/templates/index.html`, which extends `app/templates/base.html` where the count pills appear.

## Likely change points

| Change type | Primary files | Adjacent evidence and tests | Expected blast radius |
| --- | --- | --- | --- |
| Add or change a filter | `routes.py`, `services.py`, `index.html` | `test_list_tasks_can_filter_by_status`, `tests/test_tasks.py:13-17` | request input, query behavior, control state |
| Add a task field | `models.py`, template, seed data | fixtures in `tests/conftest.py:12-30` | schema, display, fixtures, initialization |
| Add a task action | `routes.py`, `services.py`, form template | status and note patterns in `tests/test_tasks.py:20-37` | validation, persistence, feedback |
| Change status vocabulary | `services.py:5`, template loops | invalid-status test, `tests/test_tasks.py:20-28` | filtering, updates, counts, presentation |

## Risk map

| Evidence-backed risk | Why it matters | Next check |
| --- | --- | --- |
| the manifest requires Python 3.12.x (`pyproject.toml:5`) | a locally passing suite on another interpreter does not prove support-policy conformance | run verification on Python 3.12 before release |
| `init_db` calls `drop_all` before recreating tables (`app/seed.py:16-21`) | running it against the wrong database destroys data | confirm environment and database URI before initialization |
| query filters accept arbitrary strings (`app/routes.py:19-21`, `app/services.py:12-16`) | unknown filters silently return an empty board | decide whether invalid values should be rejected or normalized |
| status updates validate vocabulary, but persisted priority values have no equivalent boundary (`app/services.py:5-6,42-48`) | unexpected values sort last and may escape UI assumptions | identify every task-creation path before adding validation |
| POST forms show no CSRF token (`app/templates/index.html:58-78`) | browser-originated mutations lack an evident request-forgery control | confirm deployment and security requirements before release |
| the `app` test fixture seeds two in-memory tasks rather than loading JSON seed data (`tests/conftest.py:7-36`) | seed loading and full sample behavior are not covered together | add a seed-specific check when that workflow changes |

## Open questions

- How should a new owner filter handle an absent value, an empty value, and an unknown owner?
- Which existing filter, ordering, and count behaviors should the new tests protect?

## Verification commands

```text
python -m pytest -q
python -m ruff check .
git status --short -- .
```

Run from `Implementation-start` with the book’s Python environment. The supplied owner-filter tests are intentionally red at this checkpoint. See [Setup](../SETUP.md#install-the-book-dependencies) for the interpreter commands.
