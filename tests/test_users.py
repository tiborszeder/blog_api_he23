from fastapi.testclient import TestClient
from pytest import fixture
from sqlmodel import SQLModel, Session, create_engine
from app.main import app
from app.database import get_session


sqlite_file_name = "database_test.db"
sqlite_url = f"sqlite:///{sqlite_file_name}"

connect_args = {"check_same_thread": False}
engine = create_engine(sqlite_url, connect_args=connect_args)

SQLModel.metadata.create_all(engine)

def overrite_get_session():
    with Session(engine) as session:
        yield session

app.dependency_overrides[get_session] = overrite_get_session

client = TestClient(app)

@fixture(scope="function", autouse=True)
def clear_database():
    SQLModel.metadata.drop_all(engine)
    SQLModel.metadata.create_all(engine)

def test_read_main():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Welcome to the HE23 Blog API"}

def test_create_user():
    response = client.post("/users/", json={
        "email": "homer@simpsons.com", 
        "password": "doughnut",
    })
    assert response.status_code == 201
    data = response.json()
    assert "id" in data
    assert data["email"] == "homer@simpsons.com"
    assert "password" not in data
    user_id = data["id"]

    response = client.get("/users/")
    assert response.status_code == 200
    users = response.json()
    assert len(users) == 1
    assert users[0]["email"] == "homer@simpsons.com"
    assert users[0]["id"] == user_id

def test_password_not_returned():
    response = client.post("/users/", json={
        "email": "homer@simpons.com",
        "password": "doughnut",
    })
    assert response.status_code == 201
    data = response.json()
    assert "password" not in data

    response = client.get("/users/")
    assert response.status_code == 200
    users = response.json()
    assert len(users) == 1
    assert "password" not in users[0]

def test_unique_email():
    response = client.post("/users/", json={
        "email": "homer@simpsons.com",
        "password": "doughnut",
    })
    assert response.status_code == 201

    response = client.post("/users/", json={
        "email": "homer@simpsons.com",
        "password": "doughnut",
    })
    assert response.status_code == 409
    data = response.json()
    assert data["detail"] == "Email is already taken."

def test_password_present():
    response = client.post("/users/", json={
        "email": "homer@simpsons.com"
    })
    assert response.status_code == 422
    data = response.json()
    assert data["detail"][0]["msg"] == "Field required"
    assert "password" in data["detail"][0]["loc"]

def test_get_post_detail():
    response = client.post("/users/", json={
        "email": "homer@simpsons.com",
        "password": "doughnut",
    })

    assert response.status_code == 201
    data = response.json()
    user_id = data["id"]

    response = client.post("/posts/", json={
        "title": "First Post",
        "content": "This is the content of the first post.",
        "user_id": user_id
    })

    assert response.status_code == 201
    data = response.json()
    post_id = data["id"]

    response = client.get(f"/posts/{post_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == post_id
    assert data["title"] == "First Post"

def test_post_not_found():
    response = client.get("/posts/999")
    assert response.status_code == 404
    data = response.json()
    assert data["detail"] == "Post not found"