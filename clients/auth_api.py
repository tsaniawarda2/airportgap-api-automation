from constants.endpoints import TOKENS


class AuthAPI:
    def __init__(self, client):
        self.client = client

    def create_token(self, **kwargs):
        return self.client.post(TOKENS, **kwargs)
