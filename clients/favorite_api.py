from constants.endpoints import *


class FavoriteAPI:
    def __init__(self, client):
        self.client = client

    def get_all(self):
        return self.client.get(FAVORITES)

    def get_by_id(self, fav_id):
        endpoint = FAVORITE_BY_ID.format(favorite_id=fav_id)
        return self.client.get(endpoint)

    def create(self, **kwargs):
        return self.client.post(FAVORITES, **kwargs)

    def update(self, fav_id, **kwargs):
        endpoint = FAVORITE_BY_ID.format(favorite_id=fav_id)
        return self.client.patch(endpoint, **kwargs)

    def delete(self, fav_id):
        endpoint = FAVORITE_BY_ID.format(favorite_id=fav_id)
        return self.client.delete(endpoint)

    def clear_all(self):
        return self.client.delete(CLEAR_FAVORITES)
