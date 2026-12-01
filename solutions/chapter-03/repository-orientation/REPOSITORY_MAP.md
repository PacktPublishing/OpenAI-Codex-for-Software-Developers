# Team Task Triage Board repository map

This example maps the Chapter 3 solution project. It runs locally with Python 3.12, Flask, SQLAlchemy, and SQLite. The repository root supplies the shared Python environment. This folder supplies the app and configures its own pytest and Ruff checks in `pyproject.toml`.

## Responsibilities

| Component | Responsibility |
| --- | --- |
| `app/__init__.py`, `create_app` | Configures Flask and the local SQLite database, registers the routes, and exposes the `init-db` command. |
| `app/routes.py`, `index`, `change_status`, and `create_note` | Reads query and form inputs, calls the services, and renders the board or redirects with feedback. |
| `app/services.py`, `list_tasks`, `update_status`, `add_note`, and `dashboard_counts` | Filters and orders tasks, validates and saves changes, and calculates board-wide status counts. |
| `app/models.py`, `Task` | Maps tasks to stored records. The model includes a stored owner name and status. |
| `app/templates/index.html` and `app/templates/base.html` | Render filter and update controls, task cards, status counts, and messages. |
| `tests/conftest.py`, `app` and `client` | Provide an isolated in-memory database and a Flask test client. |

## Follow a status change

1. The status form in `app/templates/index.html` submits the selected value to `POST /tasks/<task_id>/status`. The route `change_status` in `app/routes.py` reads it and calls `update_status`.
2. `update_status` in `app/services.py` checks `VALID_STATUSES`, finds the task, assigns the new value, and commits the database session. An unsupported value raises `ValueError` before the assignment.
3. The route adds a success or error message and redirects to the board. The next GET calls `index`, which loads the task list and counts, then renders them. The controls use the same status vocabulary as validation.

## Change points and checks

- **Status vocabulary.** Start with `VALID_STATUSES`. The tests in `tests/test_in_review.py` verify saving and filtering. The `test_update_status_rejects_unknown_status` case in `tests/test_tasks.py` protects rejection of unfamiliar values.
- **A new filter.** Inspect `index`, `list_tasks`, and the filter form. Use `test_list_tasks_can_filter_by_status` as nearby evidence and preserve board-wide counts from `dashboard_counts`.
- **Local data.** `init_db` in `app/seed.py` drops and recreates the tables. Only initialize a fresh sample database. The tests build fixtures separately, so a passing suite alone does not check the sample seed file.

For a future filter, decide what a missing value and an unmatched value should show, and whether the summary counts should follow the filtered list.
