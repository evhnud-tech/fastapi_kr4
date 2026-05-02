from __future__ import annotations

import pytest
from faker import Faker


fake = Faker()


@pytest.mark.asyncio
async def test_create_get_and_delete_user(async_client) -> None:
    payload = {"username": fake.user_name(), "age": fake.random_int(min=18, max=90)}

    create_response = await async_client.post("/users", json=payload)
    assert create_response.status_code == 201
    created_user = create_response.json()
    assert created_user["id"] == 1
    assert created_user["username"] == payload["username"]
    assert created_user["age"] == payload["age"]

    get_response = await async_client.get(f"/users/{created_user['id']}")
    assert get_response.status_code == 200
    assert get_response.json() == created_user

    delete_response = await async_client.delete(f"/users/{created_user['id']}")
    assert delete_response.status_code == 204
    assert delete_response.text == ""

    missing_response = await async_client.delete(f"/users/{created_user['id']}")
    assert missing_response.status_code == 404
    assert missing_response.json() == {"detail": "User not found"}


@pytest.mark.asyncio
async def test_get_missing_user_returns_404(async_client) -> None:
    response = await async_client.get("/users/999")
    assert response.status_code == 404
    assert response.json() == {"detail": "User not found"}


@pytest.mark.asyncio
async def test_multiple_users_are_created_with_incrementing_ids(async_client) -> None:
    first_payload = {"username": fake.user_name(), "age": 25}
    second_payload = {"username": fake.user_name(), "age": 31}

    first_response = await async_client.post("/users", json=first_payload)
    second_response = await async_client.post("/users", json=second_payload)

    assert first_response.json()["id"] == 1
    assert second_response.json()["id"] == 2
