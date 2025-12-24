import pytest
from httpx import AsyncClient
from unittest.mock import patch

@pytest.mark.asyncio
async def test_generate_summary_mock(client: AsyncClient):
    # Mock the AIService.generate_summary method
    with patch("app.services.ai_service.AIService.generate_summary") as mock_generate:
        mock_generate.return_value = "Mocked Summary"
        
        # Register/Login
        await client.post("/api/v1/auth/register", json={"username": "aiuser", "password": "password123"})
        login_res = await client.post("/api/v1/auth/login", data={"username": "aiuser", "password": "password123"})
        token = login_res.json()["access_token"]
        headers = {"Authorization": f"Bearer {token}"}

        response = await client.post(
            "/api/v1/generate-summary",
            json={"content": "Some book content"},
            headers=headers
        )
        assert response.status_code == 200
        assert response.json()["summary"] == "Mocked Summary"
