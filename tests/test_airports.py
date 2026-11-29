from constants.status_code import *
from data.airports_data import AIRPORT_DATA


def test_get_all_airports_success(airport_api):
    response = airport_api.get_all()
    body = response.json()
    print(body)

    assert response.status_code == OK


def test_get_airport_by_valid_id(airport_api):
    valid_id = AIRPORT_DATA["valid_id"]

    response = airport_api.get_by_id(valid_id)
    body = response.json()
    print(body)

    assert response.status_code == OK

    assert "data" in body
    assert body["data"]["id"] == valid_id
    assert body["data"]["attributes"]["city"] == "Narssarssuaq"


def test_get_airport_by_invalid_id(airport_api):
    invalid_id = AIRPORT_DATA["invalid_id"]

    response = airport_api.get_by_id(invalid_id)
    body = response.json()
    print(body)

    assert response.status_code == NOT_FOUND

    assert "errors" in body
    assert body["errors"][0]["status"] == str(NOT_FOUND)
    assert body["errors"][0]["detail"] == "The page you requested could not be found"


def test_calculate_distance_valid_airports(airport_api):
    response = airport_api.calculate(data=AIRPORT_DATA["valid_airport"])
    body = response.json()
    print(body)
    print(response.status_code)

    assert response.status_code==OK
    assert "data" in body

    assert body["data"]["attributes"]["from_airport"]["iata"] ==AIRPORT_DATA["valid_airport"]["from"]
    assert body["data"]["attributes"]["to_airport"]["iata"] ==AIRPORT_DATA["valid_airport"]["to"]
    
    attributes = body["data"]["attributes"]
    assert "kilometers" in attributes
    assert "miles" in attributes
    assert "nautical_miles" in attributes

def test_calculate_distance_with_empty_to_airport(airport_api):
    response = airport_api.calculate(data=AIRPORT_DATA["invalid_airport"])
    body = response.json()
    print(body)
    print(response.status_code)

    assert response.status_code == UNPROCESSABLE_ENTITY
    assert "errors" in body
    assert body["errors"][0]["status"] == str(UNPROCESSABLE_ENTITY)
    assert body["errors"][0]["detail"] == "Please enter valid 'from' and 'to' airports."
