import pytest
from constants.status_code import *
from data.airports_data import AUTH_DATA


@pytest.fixture
def authenticated_client(api_client, auth_api):
    response = auth_api.create_token(data=AUTH_DATA["valid_data"])
    body = response.json()

    assert response.status_code == OK
    assert "token" in body

    token = body["token"]

    api_client.set_token(token)

    return api_client
