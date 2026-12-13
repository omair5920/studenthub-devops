import pytest
import app as student_app


@pytest.fixture
def client(tmp_path, monkeypatch):
    database = tmp_path / "test_students.db"

    monkeypatch.setitem(
        student_app.app.config,
        "DATABASE",
        str(database)
    )

    student_app.app.config["TESTING"] = True

    student_app.initialize_database()

    with student_app.app.test_client() as client:
        yield client


def test_homepage(client):
    response = client.get("/")

    assert response.status_code == 200
    assert b"Student Management System" in response.data

