# tests/test_app.py
import pytest
from httpx import AsyncClient, ASGITransport
from app.main import app

# Marcamos o teste como assíncrono
@pytest.mark.asyncio
async def test_ola_mundo_deve_retornar_200():
    # Usamos o AsyncClient com o transport, que é a forma moderna
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        response = await client.get("/")
    
    assert response.status_code == 200
    assert response.json() == {"ola": "mundo"}