import pytest
from rest_framework.test import APIClient

from tests.factories import UserFactory


@pytest.fixture
def api_client() -> APIClient:
    return APIClient()


@pytest.fixture
def user(db):
    return UserFactory()


@pytest.fixture
def auth_client(api_client: APIClient, user) -> APIClient:
    """API client already authenticated as `user` (skips the JWT round trip)."""
    api_client.force_authenticate(user=user)
    return api_client
