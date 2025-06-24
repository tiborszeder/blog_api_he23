def test_login(client, user_homer):
    response = client.post('/auth/login',
                           json={'email': user_homer.email, 'password': user_homer.password})
    assert response.status_code == 200

def test_login_invalid(client):
    response = client.post('/auth/login',
                           json={'email': 'wrong@email.com', 'password': 'wrongpassword'})
    assert response.status_code == 401