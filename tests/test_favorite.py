from constants.status_code import *
from data.airports_data import FAVORITE_DATA


def test_create_favorite_valid_airport_id(favorite_api):
    response = favorite_api.create(data=FAVORITE_DATA["valid_data"])
    body = response.json()
    print(body)

    assert response.status_code == CREATED
    assert "data" in body
    assert (
        body["data"]["attributes"]["airport"]["iata"]
        == FAVORITE_DATA["valid_data"]["airport_id"]
    )
    assert body["data"]["attributes"]["note"] == FAVORITE_DATA["valid_data"]["note"]


def test_create_favorite_invalid_airport_id(favorite_api):
    response = favorite_api.create(data=FAVORITE_DATA["invalid_data"])
    body = response.json()
    print(body)

    assert response.status_code == UNPROCESSABLE_ENTITY
    assert "errors" in body
    assert body["errors"][0]["status"] == str(UNPROCESSABLE_ENTITY)
    assert body["errors"][0]["detail"] == "Airport Please enter a valid airport code"


def test_create_favorite_duplicate(favorite_api):
    response = favorite_api.create(data=FAVORITE_DATA["valid_data"])
    body = response.json()
    print(body)

    assert response.status_code == UNPROCESSABLE_ENTITY
    assert "errors" in body
    assert body["errors"][0]["status"] == str(UNPROCESSABLE_ENTITY)
    assert (
        body["errors"][0]["detail"]
        == "Airport This airport is already in your favorites"
    )


def test_get_all_favorites_success(favorite_api):
    response = favorite_api.get_all()
    body = response.json()
    print(body)

    assert response.status_code == OK
    assert "data" in body


def test_get_favorite_by_valid_id(favorite_api, created_favorite):
    valid_id = created_favorite

    response = favorite_api.get_by_id(valid_id)
    body = response.json()
    print(body)

    assert response.status_code == OK

    assert "data" in body
    assert body["data"]["id"] == valid_id


def test_get_favorite_by_invalid_id(favorite_api):
    invalid_id = FAVORITE_DATA["invalid_fav_id"]

    response = favorite_api.get_by_id(invalid_id)
    body = response.json()
    print(body)

    assert response.status_code == NOT_FOUND

    assert "errors" in body
    assert body["errors"][0]["status"] == str(NOT_FOUND)
    assert body["errors"][0]["detail"] == "The page you requested could not be found"


def test_update_favorite_by_valid_id(favorite_api, created_favorite):
    valid_id = created_favorite
    update_note = FAVORITE_DATA["update_note"]

    response = favorite_api.update(valid_id, data=update_note)
    body = response.json()
    print(body)

    assert response.status_code == OK
    assert "data" in body

    assert body["data"]["id"] == valid_id
    assert body["data"]["attributes"]["note"] == update_note["note"]


def test_update_favorite_by_invalid_id(favorite_api):
    valid_id = FAVORITE_DATA["invalid_fav_id"]
    update_note = FAVORITE_DATA["update_note"]

    response = favorite_api.update(valid_id, data=update_note)
    body = response.json()
    print(body)
    print(response.status_code)

    assert response.status_code == NOT_FOUND

    assert "errors" in body
    assert body["errors"][0]["status"] == str(NOT_FOUND)
    assert body["errors"][0]["detail"] == "The page you requested could not be found"


def test_delete_favorite_by_valid_id(favorite_api, created_favorite):
    valid_id = created_favorite

    response = favorite_api.delete(valid_id)

    assert response.status_code == NO_CONTENT
    assert response.text == ""


def test_delete_favorite_by_invalid_id(favorite_api):
    invalid_id = FAVORITE_DATA["invalid_fav_id"]

    response = favorite_api.delete(invalid_id)
    body = response.json()

    assert response.status_code == NOT_FOUND

    assert "errors" in body
    assert body["errors"][0]["status"] == str(NOT_FOUND)
    assert body["errors"][0]["detail"] == "The page you requested could not be found"


def test_clear_all_favorites_success(favorite_api):
    response = favorite_api.clear_all()

    assert response.status_code == NO_CONTENT
    assert response.text == ""


def test_clear_all_favorites_unauthorized(unauthenticated_favorite_api):
    response = unauthenticated_favorite_api.clear_all()

    body = response.json()
    print(body)
    print(response.status_code)
    assert response.status_code == UNAUTHORIZED

    assert "errors" in body
    assert body["errors"][0]["status"] == str(UNAUTHORIZED)
    assert (
        body["errors"][0]["detail"]
        == "You are not authorized to perform the requested action."
    )
