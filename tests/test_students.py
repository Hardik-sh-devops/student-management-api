def test_get_all_students(client):
    response = client.get("/api/v1/students")

    assert response.status_code == 200
    assert response.json() == []


def test_get_student_by_id(client):
    create_response = client.post(
        "/api/v1/students",
        json={
            "name": "Rahul",
            "age": 22,
            "email": "rahul@example.com"
        }
    )

    student_id = create_response.json()["id"]

    response = client.get(f"/api/v1/students/{student_id}")

    assert response.status_code == 200
    assert response.json()["name"] == "Rahul"
    assert response.json()["age"] == 22
    
def test_create_student(client):
    response = client.post(
        "/api/v1/students",
        json={
            "name": "Amit",
            "age": 24,
            "email": "amit@example.com"
        }
    )

    assert response.status_code == 201
    assert response.json()["name"] == "Amit"
    assert response.json()["age"] == 24
    assert response.json()["email"] == "amit@example.com"
    assert "id" in response.json()

def test_update_student(client):
    create_response = client.post(
        "/api/v1/students",
        json={
            "name": "Rahul",
            "age": 22,
            "email": "rahul@example.com"
        }
    )

    student_id = create_response.json()["id"]

    response = client.put(
        f"/api/v1/students/{student_id}",
        json={
            "name": "Rahul Sharma",
            "age": 25,
            "email": "rahul.updated@example.com"
        }
    )


def test_delete_student(client):
    create_response = client.post(
        "/api/v1/students",
        json={
            "name": "Amit",
            "age": 24,
            "email": "amit@example.com"
        }
    )

    student_id = create_response.json()["id"]

    response = client.delete(f"/api/v1/students/{student_id}")

    assert response.status_code == 204

    # Verify that the student no longer exists
    get_response = client.get(f"/api/v1/students/{student_id}")

    assert get_response.status_code == 404


def test_get_nonexistent_student(client):
    response = client.get("/api/v1/students/99999")

    assert response.status_code == 404
    assert response.json() == {"detail": "Student not found"}


def test_update_nonexistent_student(client):
    response = client.put(
        "/api/v1/students/99999",
        json={
            "name": "Rahul",
            "age": 22,
            "email": "rahul@example.com"
        }
    )

    assert response.status_code == 404

def test_delete_nonexistent_student(client):
    response = client.delete("/api/v1/students/99999")

    assert response.status_code == 404


