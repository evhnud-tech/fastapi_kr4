from __future__ import annotations

import pytest
from httpx import ASGITransport, AsyncClient

from app.main import app
from app.storage import reset_user_storage


@pytest.fixture(autouse=True)
def clean_users_storage() -> None:
    reset_user_storage()
    yield
    reset_user_storage()


@pytest.fixture
async def async_client() -> AsyncClient:
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://testserver") as client:
        yield client
