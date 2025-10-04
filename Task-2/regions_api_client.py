import requests
from requests import Response


class RegionsApiClient:
    def __init__(self):
        self.base_url = 'https://regions-test.2gis.com'

    def _get_auth_token(self) -> str:
        response = requests.post(self.base_url + '/v1/auth/tokens')
        response.raise_for_status()

        return response.headers['Set-Cookie']

    def _send_api_request(self, endpoint: str, data: dict) -> Response:
        headers = {
            'Content-Type': 'application/x-www-form-urlencoded',
            'Cookie': self._get_auth_token()
        }
        print('=========')
        print('Request: ', data)
        response = requests.post(self.base_url + endpoint, data=data, headers=headers)
        print('Response Status Code:', response.status_code)
        print('Response Body: ', response.content.decode('unicode-escape'))
        print('=========')
        return response

    def create_favorite_place(self, data: dict) -> Response:
        return self._send_api_request('/v1/favorites', data)
