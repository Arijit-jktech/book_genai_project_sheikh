import pytest
from httpx import AsyncClient

@pytest.mark.asyncio
async def test_create_book(client: AsyncClient):
    # Register and login to get token
    await client.post("/api/v1/auth/register", json={"username": "bookuser", "password": "password123"})
    login_res = await client.post("/api/v1/auth/login", data={"username": "bookuser", "password": "password123"})
    token = login_res.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    response = await client.post(
        "/api/v1/books/",
        json={
            "title": "Test Book",
            "author": "Test Author",
            "genre": "Fiction",
            "year_published": 2024,
            "summary": "A test book summary."
        },
        headers=headers
    )
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Test Book"
    assert data["author"] == "Test Author"

@pytest.mark.asyncio
async def test_read_books(client: AsyncClient):
    response = await client.get("/api/v1/books/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)
