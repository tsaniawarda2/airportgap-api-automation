AIRPORT_DATA = {
    "valid_id": "UAK",
    "invalid_id": "INVALID",
    "valid_airport": {"from": "THU", "to": "IND"},
    "invalid_airport": {"from": "THU", "to": ""},
}


AUTH_DATA = {
    "valid_data": {"email": "harry@mail.com", "password": "harry123"},
    "invalid_email": {"email": "invalid@gmail.com", "password": "harry123"},
    "incorrect_pw": {"email": "harry@mail.com", "password": "incorrectpw"},
}

FAVORITE_DATA = {
    "valid_data": {"airport_id": "IND", "note": "My favorite airport"},
    "invalid_data": {"airport_id": "INVALID", "note": "My favorite airport"},
    "invalid_fav_id": "non-existent-id",
    "update_note": {"note": "Updated favorite airport note"},
}
