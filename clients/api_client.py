import requests
from config.settings import BASE_URL


class APIClient:
    def __init__(self):
        self.base_url = BASE_URL
        # Membuat satu session untuk semua request
        self.session = requests.Session()

    # --------- Generic HTTP Methods ---------
    def post(self, endpoint, **kwargs):
        # Memungkinkan untuk mengirim berbagai parameter tanpa harus mendefinisikannya satu per satu
        return self.session.post(self.base_url + endpoint, **kwargs)

    def get(self, endpoint, **kwargs):
        return self.session.get(self.base_url + endpoint, **kwargs)

    def patch(self, endpoint, **kwargs):
        return self.session.patch(self.base_url + endpoint, **kwargs)

    def delete(self, endpoint, **kwargs):
        return self.session.delete(self.base_url + endpoint, **kwargs)

    def set_token(self, token):
        return self.session.headers.update({"Authorization": f"Bearer {token}"})

    # --------- Airport HTTP Methods ---------
    def close(self):
        self.session.close()


"""
**kwargs digunakan supaya request bisa menerima parameter tambahan seperti:
- params untuk query parameters.
- headers untuk request headers.
- json untuk request body (jika diperlukan).
"""
