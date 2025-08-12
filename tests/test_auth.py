def test_login(client, user_homer):
    import jwt

    response = client.post('/auth/login',
                           json={'email': user_homer.email, 'password': user_homer.password})
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    payload = jwt.decode(data["access_token"], options={"verify_signature": False})
    assert payload["user_id"] == user_homer.id
    
def test_login_invalid(client):
    response = client.post('/auth/login',
                           json={'email': 'wrong@email.com', 'password': 'wrongpassword'})
    assert response.status_code == 401