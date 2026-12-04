from datetime import datetime, timedelta

from app.models import Task, db
from app.services import list_owners, list_tasks


def test_list_tasks_can_filter_by_owner(app):
    with app.app_context():
        db.session.add(Task(title="Lowercase owner", description="Case variant", owner="avery"))
        db.session.commit()
        tasks = list_tasks(owner="Avery")

    assert [task.title for task in tasks] == ["Urgent todo"]


def test_owner_filter_composes_with_status_and_priority(app):
    with app.app_context():
        tasks = list_tasks(owner="Sam", status="blocked", priority="medium")
        assert not list_tasks(owner="Avery", status="blocked", priority="medium")
        assert not list_tasks(owner="Sam", status="todo", priority="medium")
        assert not list_tasks(owner="Sam", status="blocked", priority="urgent")

    assert [task.title for task in tasks] == ["Blocked medium"]


def test_blank_owner_preserves_all_tasks(app, client):
    with app.app_context():
        titles = [task.title for task in list_tasks(owner="")]
    assert titles == ["Urgent todo", "Blocked medium"]

    missing_owner = client.get("/?status=todo")
    blank_owner = client.get("/?status=todo&owner=")

    for response in (missing_owner, blank_owner):
        assert response.status_code == 200
        assert b"Urgent todo" in response.data
        assert b"Blocked medium" not in response.data


def test_unknown_owner_uses_empty_state(client):
    for owner in ("Nobody", "   "):
        response = client.get("/", query_string={"owner": owner})
        assert response.status_code == 200
        assert b"No tasks match the current filters." in response.data


def test_owner_choices_are_distinct_sorted_and_selected(app, client):
    with app.app_context():
        db.session.add_all(
            [
                Task(title="Another Avery task", description="Duplicate choice", owner="Avery"),
                Task(title="Another Sam task", description="Duplicate choice", owner="Sam"),
                Task(title="Blank owner task", description="Excluded choice", owner=""),
            ]
        )
        db.session.commit()
        owners = list_owners()

    response = client.get("/?owner=Avery")
    html = response.get_data(as_text=True)

    assert owners == ["Avery", "Sam"]
    assert html.count('<option value="Avery"') == 1
    assert html.count('<option value="Sam"') == 1
    assert '<option value="Avery" selected' in html


def test_owner_filter_does_not_change_global_counts(app, client):
    with app.app_context():
        first_task = Task.query.filter_by(title="Urgent todo").one()
        db.session.add_all(
            [
                Task(
                    title="Later urgent task",
                    description="Equal priority, later creation",
                    owner="Avery",
                    status="doing",
                    priority="urgent",
                    created_at=first_task.created_at + timedelta(days=1),
                ),
                Task(
                    title="Earlier low priority task",
                    description="Earlier creation, lower priority",
                    owner="Avery",
                    status="doing",
                    priority="low",
                    created_at=datetime(2020, 1, 1),
                ),
            ]
        )
        db.session.commit()

    response = client.get("/?owner=Avery")

    assert response.status_code == 200
    assert b"todo: 1" in response.data
    assert b"blocked: 1" in response.data
    assert b"doing: 2" in response.data
    assert b"Blocked medium" not in response.data
    first = response.data.index(b"Urgent todo")
    second = response.data.index(b"Later urgent task")
    third = response.data.index(b"Earlier low priority task")
    assert first < second < third
