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


def test_add_student(client):
    response = client.post("/add", data={
        "name": "Ahmed Ali",
        "email": "ahmed@example.com",
        "department": "Software Engineering",
        "semester": "7"
    }, follow_redirects=True)

    assert response.status_code == 200
    assert b"Ahmed Ali" in response.data
    assert b"Student registered successfully!" in response.data


def test_update_student(client):
    client.post("/add", data={
        "name": "Ahmed Ali",
        "email": "ahmed@example.com",
        "department": "Software Engineering",
        "semester": "7"
    })

    response = client.post("/update/1", data={
        "name": "Ahmed Khan",
        "email": "ahmed@example.com",
        "department": "Computer Science",
        "semester": "8"
    }, follow_redirects=True)

    assert response.status_code == 200
    assert b"Ahmed Khan" in response.data
    assert b"Student updated successfully!" in response.data


def test_delete_student(client):
    client.post("/add", data={
        "name": "Ahmed Ali",
        "email": "ahmed@example.com",
        "department": "Software Engineering",
        "semester": "7"
    })

    response = client.post(
        "/delete/1",
        follow_redirects=True
    )

    assert response.status_code == 200
    assert b"Student deleted successfully!" in response.data
    assert b"No students registered yet" in response.data
