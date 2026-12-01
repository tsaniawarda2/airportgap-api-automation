import pytest
from constants.status_code import *


@pytest.fixture
def created_favorite(favorite_api, airport_api):
    # Get all airport
    airports_res = airport_api.get_all()
    air_body = airports_res.json()

    assert airports_res.status_code == OK

    # Get 1 id in airport
    airports = air_body["data"]
    airport_id = airports[0]["id"]
    print(airport_id)

    # Create favorite
    fav_res = favorite_api.create(
        data={"airport_id": airport_id, "note": "Favorite created for testing"}
    )
    fav_body = fav_res.json()

    assert fav_res.status_code == CREATED

    # Get fav id
    fav_id = fav_body["data"]["id"]
    print(fav_id)

    yield fav_id

    # Cleanup
    favorite_api.delete(fav_id)
