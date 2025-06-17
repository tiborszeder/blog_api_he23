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

def test_created_at_field(client, first_post):
    response = client.get(f"/posts/{first_post.id}")
    assert response.status_code == 200
    data = response.json()
    assert "created_at" in data
    assert data["created_at"] is not None

    # Check if created_at is not more than 5 seconds old
    from datetime import datetime
    created_at = datetime.fromisoformat(data["created_at"].replace("Z", "+00:00"))
    now = datetime.now()
    assert (now - created_at).total_seconds() < 5, "created_at should be recent"
    assert created_at <= now, "created_at should not be in the future"