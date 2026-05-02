from __future__ import annotations

import pytest


@pytest.mark.asyncio
async def test_validation_success(async_client) -> None:
    payload = {
        "username": "alice",
        "age": 25,
        "email": "alice@example.com",
        "password": "secret123",
        "phone": "+123456789",
    }

    response = await async_client.post("/validation/users", json=payload)
    assert response.status_code == 200
    assert response.json()["message"] == "Payload is valid"
    assert response.json()["user"]["username"] == "alice"


@pytest.mark.asyncio
async def test_validation_error_handler(async_client) -> None:
    payload = {
        "username": "alice",
        "age": 17,
        "email": "not-an-email",
        "password": "short",
    }

    response = await async_client.post("/validation/users", json=payload)
    assert response.status_code == 422
    body = response.json()
    assert body["detail"] == "Request validation failed"
    assert body["errors"]


@pytest.mark.asyncio
async def test_custom_exception_a_handler(async_client) -> None:
    response = await async_client.get("/custom-errors/a")
    assert response.status_code == 409
    assert response.json() == {
        "error": {"code": 409, "message": "Feature flag is disabled"}
    }


@pytest.mark.asyncio
async def test_custom_exception_b_handler(async_client) -> None:
    response = await async_client.get("/custom-errors/b/99")
    assert response.status_code == 404
    assert response.json() == {
        "error": {"code": 404, "message": "Resource 99 was not found"}
    }
