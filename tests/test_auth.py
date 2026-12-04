import pytest
from django.urls import reverse


@pytest.mark.django_db
def test_obtain_jwt_with_valid_credentials(api_client, user):
    response = api_client.post(
        reverse("token_obtain_pair"),
        {"username": user.username, "password": "test-pass-123"},
        format="json",
    )

    assert response.status_code == 200
    assert {"access", "refresh"} <= response.json().keys()


@pytest.mark.django_db
def test_obtain_jwt_with_wrong_password_is_rejected(api_client, user):
    response = api_client.post(
        reverse("token_obtain_pair"),
        {"username": user.username, "password": "wrong"},
        format="json",
    )

    assert response.status_code == 401
