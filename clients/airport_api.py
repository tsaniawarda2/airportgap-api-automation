from constants.endpoints import *


class AirportAPI:
    def __init__(self, client):
        self.client = client

    def get_all(self):
        return self.client.get(AIRPORTS)

    def get_by_id(self, airport_id, **kwargs):
        endpoint = AIRPORT_BY_ID.format(airport_id=airport_id)
        return self.client.get(endpoint, **kwargs)

    def calculate(self, **kwargs):
        return self.client.post(AIRPORT_DISTANCE, **kwargs)
