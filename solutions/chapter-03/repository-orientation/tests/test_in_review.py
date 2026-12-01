from app.models import Task, db
from app.services import update_status


def test_update_status_persists_in_review(app):
    with app.app_context():
        task_id = Task.query.filter_by(title="Urgent todo").one().id

        update_status(task_id, "in_review")
        db.session.remove()

        assert db.session.get(Task, task_id).status == "in_review"


def test_board_can_save_and_filter_tasks_in_review(app, client):
    with app.app_context():
        task_id = Task.query.filter_by(title="Urgent todo").one().id

    saved = client.post(
        f"/tasks/{task_id}/status",
        data={"status": "in_review"},
        follow_redirects=True,
    )
    assert saved.status_code == 200
    assert b"Status updated." in saved.data

    filtered = client.get("/", query_string={"status": "in_review"})
    assert filtered.status_code == 200
    assert b'<option value="in_review" selected>' in filtered.data
    assert b"<dd>in_review</dd>" in filtered.data
    assert b"in_review: 1" in filtered.data
    assert b"Urgent todo" in filtered.data
    assert b"Blocked medium" not in filtered.data
