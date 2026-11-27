import pytest

# mengambil fungsi Playwright untuk menjalankan browser secara synchronous
from playwright.sync_api import sync_playwright
from config.settings import HEADLESS, SLOWMO


# untuk membuat fixture
@pytest.fixture
def page():
    # untuk menjalankan Playwright
    with sync_playwright() as p:
        # untuk membuka browser
        browser = p.chromium.launch(headless=HEADLESS, slow_mo=SLOWMO)

        try:
            # untuk membuat halaman
            page = browser.new_page()
            # untuk memberikan objek page ke test sekaligus menjalankan teardown setelah test selesai
            yield page

        finally:
            browser.close()
