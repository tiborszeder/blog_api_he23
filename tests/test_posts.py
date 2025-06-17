def test_get_post_detail(client, first_post):
    response = client.get(f"/posts/{first_post.id}")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == first_post.id
    assert data["title"] == "First Post"

def test_post_not_found(client):
    response = client.get("/posts/999")
    assert response.status_code == 404
    data = response.json()
    assert data["detail"] == "Post not found"