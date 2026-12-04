import re
from urllib.parse import parse_qs, urlsplit

from app.models import Task, db


def _location_query(response):
    assert response.status_code == 302
    location = urlsplit(response.headers["Location"])
    assert (location.scheme, location.netloc, location.path, location.fragment) == ("", "", "/", "")
    return parse_qs(location.query, keep_blank_values=True)


def _task_id(app):
    with app.app_context():
        return Task.query.filter_by(title="Urgent todo").one().id


def test_filtered_board_renders_note_form_with_active_filters(app, client):
    task_id = _task_id(app)
    response = client.get("/?status=todo&priority=urgent&owner=Avery")

    assert response.status_code == 200
    note_form = re.search(
        rf'<form method="post" action="/tasks/{task_id}/notes">(.*?)</form>',
        response.get_data(as_text=True),
        re.DOTALL,
    )
    assert note_form is not None
    assert 'name="return_status" value="todo"' in note_form.group(1)
    assert 'name="return_priority" value="urgent"' in note_form.group(1)
    assert 'name="return_owner" value="Avery"' in note_form.group(1)


def test_note_form_preserves_active_filters(app, client):
    client.application.config["SECRET_KEY"] = "test"
    task_id = _task_id(app)
    response = client.post(
        f"/tasks/{task_id}/notes",
        data={
            "note": "Reviewed",
            "return_status": "todo",
            "return_priority": "urgent",
            "return_owner": "Avery",
        },
    )

    assert _location_query(response) == {
        "owner": ["Avery"],
        "priority": ["urgent"],
        "status": ["todo"],
    }
    with app.app_context():
        assert db.session.get(Task, task_id).notes == "Reviewed"


def test_rejected_note_also_preserves_active_filters(app, client):
    client.application.config["SECRET_KEY"] = "test"
    task_id = _task_id(app)
    with app.app_context():
        original_notes = db.session.get(Task, task_id).notes

    response = client.post(
        f"/tasks/{task_id}/notes",
        data={"note": " ", "return_owner": "Avery"},
    )

    assert _location_query(response) == {"owner": ["Avery"]}
    with app.app_context():
        assert db.session.get(Task, task_id).notes == original_notes


def test_note_redirect_ignores_unapproved_return_fields(app, client):
    client.application.config["SECRET_KEY"] = "test"
    response = client.post(
        f"/tasks/{_task_id(app)}/notes",
        data={"note": "Reviewed", "return_owner": "Avery", "return_to": "unused"},
    )

    assert _location_query(response) == {"owner": ["Avery"]}
