import pytest
from clients.api_client import APIClient
from clients.airport_api import AirportAPI
from clients.auth_api import AuthAPI
from clients.favorite_api import FavoriteAPI


@pytest.fixture
def api_client():
    client = APIClient()
    yield client

    client.close()


@pytest.fixture
def airport_api(api_client):
    return AirportAPI(api_client)


@pytest.fixture
def auth_api(api_client):
    return AuthAPI(api_client)


@pytest.fixture
def favorite_api(authenticated_client):
    return FavoriteAPI(authenticated_client)

@pytest.fixture
def unauthenticated_favorite_api(api_client):
    return FavoriteAPI(api_client)
