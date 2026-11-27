"""
__init__ adalah method khusus yang dijalankan ketika objek dibuat.
page adalah parameter yang kita kirim dari test.
self.page menyimpan objek page agar bisa digunakan oleh seluruh method dalam class.
"""


class LoginPage:
    def __init__(self, page):
        self.page = page

        # Locators
        self.input_username_field = page.get_by_placeholder("Username")
        self.input_password_field = page.get_by_placeholder("Password")
        self.button_login = page.get_by_role("button", name="Login")
        self.error_message = page.get_by_text("Invalid credentials")

    def input_username(self, username):
        self.input_username_field.fill(username)

    def input_password(self, password):
        self.input_password_field.fill(password)

    def click_login(self):
        self.button_login.click()
