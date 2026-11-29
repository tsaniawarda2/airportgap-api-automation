from constants.status_code import *
from data.airports_data import AUTH_DATA


def test_generate_token(auth_api):
    response = auth_api.create_token(data=AUTH_DATA["valid_data"])
    body = response.json()

    print(body)

    assert response.status_code == OK
    assert "token" in body


def test_generate_token_invalid_email(auth_api):
    response = auth_api.create_token(data=AUTH_DATA["invalid_email"])
    body = response.json()

    print(body)

    assert response.status_code == UNAUTHORIZED
    assert "errors" in body
    assert body["errors"][0]["status"] == str(UNAUTHORIZED)
    assert (
        body["errors"][0]["detail"]
        == "You are not authorized to perform the requested action."
    )

def test_generate_token_incorrect_password(auth_api):
    response = auth_api.create_token(data=AUTH_DATA["incorrect_pw"])
    body = response.json()

    print(body)

    assert response.status_code == UNAUTHORIZED
    assert "errors" in body
    assert body["errors"][0]["status"] == str(UNAUTHORIZED)
    assert (
        body["errors"][0]["detail"]
        == "You are not authorized to perform the requested action."
    )
