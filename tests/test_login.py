import pytest
from playwright.sync_api import expect

from constants.urls import LOGIN_URL
from data.login_data import LOGIN_DATA


@pytest.fixture(autouse=True)  # Fixture berjalan otomatis
def setup(page):
    page.goto(LOGIN_URL, wait_until="domcontentloaded", timeout=30000)


"""
test_case --> nama parameter yang menerima data

"invalid_password",
"invalid_username",
--> data yang akan diberikan secara bergantian ke test function
"""


@pytest.mark.parametrize("test_case", ["invalid_username", "incorrect_password"])
def test_login_invalid_credentials(page, login_page, test_case):

    # Get test data
    username = LOGIN_DATA[test_case]["username"]
    password = LOGIN_DATA[test_case]["password"]

    # Test Steps
    login_page.input_username(username)
    login_page.input_password(password)
    login_page.click_login()

    # Expected result
    error_message = page.get_by_text("Invalid credentials")

    expect(error_message).to_be_visible()


# @pytest.mark.parametrize(
#     "test_case, expected_count",
#     [("empty_username", 1), ("empty_password", 1), ("empty_credentials", 2)],
# )
# def test_login_required_field(page, test_case, expected_count):
#     # login_page = LoginPage(page)

#     # Get test data
#     username = LOGIN_DATA[test_case]["username"]
#     password = LOGIN_DATA[test_case]["password"]

#     # Test Steps
#     login_page.input_username(username)
#     login_page.input_password(password)
#     login_page.click_login()

#     # Expected result
#     error_message = page.get_by_text("Required")
#     expect(error_message).to_have_count(expected_count)
