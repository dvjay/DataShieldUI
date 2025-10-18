def test_health_check(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json["status"] == "healthy"

def test_create_item(client):
    response = client.post("/api/v1/items", json={
        "name": "Test Item",
        "price": "19.99",
        "quantity": 10
    })
    assert response.status_code == 201
    assert response.json["name"] == "Test Item"

def test_get_items(client):
    response = client.get("/api/v1/items")
    assert response.status_code == 200
    assert "items" in response.json