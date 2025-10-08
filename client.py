import requests
import json


class Client:
    def __init__(self, base_url: str = "https://openlibrary.org"):
        self.base_url = base_url
        self.session = requests.Session()
        self.session.headers.update({"User-Agent": "comp370-exercise1/1.0"})

    def search_author(self, q: str) -> dict:
        url = f"{self.base_url}/search/authors.json"
        params = {"q": q}
        response = self.session.get(url, params=params)
        response.raise_for_status()
        return response.json()

    def get_author(self, id: str) -> dict:
        url = f"{self.base_url}/authors/{id}.json"
        response = self.session.get(url)
        response.raise_for_status()
        return response.json()

    def get_works(self, author_id: str, limit: int = 100, offset: int = 0) -> dict:
        url = f"{self.base_url}/authors/{author_id}/works.json"
        params = {"limit": limit, "offset": offset}
        response = self.session.get(url, params=params)
        response.raise_for_status()
        return response.json()
