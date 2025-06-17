def test_read_main(client):
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Welcome to the HE23 Blog API"}

def test_create_user(client):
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

def test_password_not_returned(client, user_homer):
    response = client.get("/users/")
    assert response.status_code == 200
    users = response.json()
    assert len(users) == 1
    assert "password" not in users[0]

def test_unique_email(client, user_homer):
    response = client.post("/users/", json={
        "email": "homer@simpsons.com",
        "password": "doughnut",
    })
    assert response.status_code == 409
    data = response.json()
    assert data["detail"] == "Email is already taken."

def test_password_present(client):
    response = client.post("/users/", json={
        "email": "homer@simpsons.com"
    })
    assert response.status_code == 422
    data = response.json()
    assert data["detail"][0]["msg"] == "Field required"
    assert "password" in data["detail"][0]["loc"]