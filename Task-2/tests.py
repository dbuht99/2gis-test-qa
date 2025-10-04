import unittest
from datetime import datetime
from time import sleep

import requests
from requests import Response

from regions_api_client import RegionsApiClient


class RegionsApiTestCase(unittest.TestCase):
    def setUp(self):
        self.client = RegionsApiClient()

    def _assert_correct_response(self, expected_data: dict, actual_response: Response):
        self.assertEqual(200, actual_response.status_code)
        response_data = actual_response.json()
        self.assertIsNone(response_data.get('error'))
        for key in expected_data:
            if key == 'lat' or key == 'lon':
                self.assertEqual(round(expected_data[key], 6), response_data[key])
            elif isinstance(expected_data[key], str) :
                self.assertEqual(expected_data[key].strip(), response_data[key])
            else:
                self.assertEqual(expected_data[key], response_data.get(key))
        self.assertIsNotNone(response_data.get('id'))
        self.assertIsNotNone(response_data.get('created_at'))

        if 'color' not in expected_data:
            self.assertEqual(None, response_data.get('color'))

    def _assert_validation_error(self, expected_msg: str, response: Response):
        self.assertEqual(400, response.status_code)
        response_data = response.json()
        self.assertIsNotNone(response_data.get('error'))
        self.assertIsNone(response_data.get('id'))
        self.assertEqual(expected_msg, response_data['error']['message'])

    def test_title_len_999(self):
        """Проверка максимально допустимой длины title"""

        data = {
            'title': 'A' * 999,
            'lat': 10,
            'lon': 10,
            'color': 'RED'
        }

        response = self.client.create_favorite_place(data)
        self._assert_correct_response(data, response)

    # (Bug-1)
    def test_title_len_1000(self):
        """Проверка длины title, больше допустимой (1000 символов)"""

        data = {
            'title': 'A' * 1000,
            'lat': 10,
            'lon': 10,
            'color': 'RED'
        }

        response = self.client.create_favorite_place(data)
        self._assert_validation_error("Параметр 'title' должен содержать не более 999 символов", response)

    def test_title_len_1001(self):
        """Проверка длины title, больше допустимой (1001 символов)"""

        data = {
            'title': 'A' * 1001,
            'lat': 10,
            'lon': 10,
            'color': 'RED'
        }

        response = self.client.create_favorite_place(data)
        self._assert_validation_error("Параметр 'title' должен содержать не более 999 символов", response)

    def test_title_len_998(self):
        """Проверка максимально допустимой длины title (998 символов)"""

        data = {
            'title': 'A' * 998,
            'lat': 10,
            'lon': 10,
            'color': 'RED'
        }

        response = self.client.create_favorite_place(data)
        self._assert_correct_response(data, response)

    def test_title_len_1(self):
        """Проверка минимально допустимой длины title (1 символ)"""

        data = {
            'title': 'A' * 1,
            'lat': 10,
            'lon': 10,
            'color': 'RED'
        }

        response = self.client.create_favorite_place(data)
        self._assert_correct_response(data, response)

    def test_title_len_2(self):
        """Проверка минимально допустимой длины title (2 символ)"""

        data = {
            'title': 'A' * 2,
            'lat': 10,
            'lon': 10,
            'color': 'RED'
        }

        response = self.client.create_favorite_place(data)
        self._assert_correct_response(data, response)

    def test_title_empty(self):
        """Проверка пустого значения в title"""

        data = {
            'title': '',
            'lat': 10,
            'lon': 10,
            'color': 'RED'
        }

        response = self.client.create_favorite_place(data)
        self._assert_validation_error("Параметр 'title' не может быть пустым", response)

    # (Bug-11)
    def test_title_none(self):
        """Проверка передачи запроса без параметра title"""

        data = {
            'lat': 82.918501,
            'lon': 10,
            'color': 'RED'
        }

        response = self.client.create_favorite_place(data)
        self._assert_validation_error("Параметр 'title' является обязательным", response)

    # (Bug-7)
    def test_title_chinese(self):
        """Проверка наличия букв китайского алфавита в title"""

        data = {
            'title': '你好',
            'lat': 10,
            'lon': 10,
            'color': 'RED'
        }

        response = self.client.create_favorite_place(data)
        self._assert_validation_error("Параметр 'title' не должен содержать данные символы", response)

    def test_title_numbers(self):
        """Проверка наличия цифр в title"""

        data = {
            'title': '123',
            'lat': 10,
            'lon': 10,
            'color': 'RED'
        }

        response = self.client.create_favorite_place(data)
        self._assert_correct_response(data, response)

    def test_title_punctuation(self):
        """Проверка наличия знаков препинания в title"""

        data = {
            'title': '123',
            'lat': 10,
            'lon': 10,
            'color': 'RED'
        }

        response = self.client.create_favorite_place(data)
        self._assert_correct_response(data, response)

    def test_title_cyrillic(self):
        """Проверка наличия кириллицы в title"""

        data = {
            'title': 'Дом',
            'lat': 10,
            'lon': 10,
            'color': 'RED'
        }

        response = self.client.create_favorite_place(data)
        self._assert_correct_response(data, response)

    # (Bug-7)
    def test_title_symbols(self):
        """Проверка наличия символов в title"""

        data = {
            'title': '&$',
            'lat': 10,
            'lon': 10,
            'color': 'RED'
        }

        response = self.client.create_favorite_place(data)
        self._assert_validation_error("Параметр 'title' не должен содержать данные символы", response)

    # (Bug-8)
    def test_title_spaces(self):
        """Проверка только пробелов в title"""

        data = {
            'title': ' ' * 5,
            'lat': 10,
            'lon': 10,
            'color': 'RED'
        }

        response = self.client.create_favorite_place(data)
        self._assert_correct_response(data, response)

    # (Bug-8)
    def test_title_trim(self):
            """Проверка удаления пробелов в начале и конце строки"""

            data = {
                'title': ' Sea ',
                'lat': 10,
                'lon': 10,
                'color': 'RED'
            }

            response = self.client.create_favorite_place(data)
            self._assert_correct_response(data, response)

    #  (Bug-10)
    def test_lat_infinity(self):
        """Проверка значения infinity в lat"""

        data = {
            'title': 'Forest',
            'lat': 'Infinity',
            'lon': 10,
            'color': 'RED'
        }

        response = self.client.create_favorite_place(data)
        self._assert_validation_error("Параметр 'lat' должен быть числом", response)

    #  (Bug-10)
    def test_lat_minus_infinity(self):
        """Проверка значения -infinity в lat"""

        data = {
            'title': 'Forest',
            'lat': '-Infinity',
            'lon': 10,
            'color': 'RED'
        }

        response = self.client.create_favorite_place(data)
        self._assert_validation_error("Параметр 'lat' должен быть числом", response)

    def test_lat_zero(self):
        """Проверка передачи 0 в lat"""

        data = {
            'title': 'Forest',
            'lat': 0,
            'lon': 50,
            'color': 'RED'
        }

        response = self.client.create_favorite_place(data)
        self._assert_correct_response(data, response)

    # (Bug-2)
    def test_lat_lon_zero(self):
        """Проверка передачи 0 в lat и lon"""

        data = {
            'title': 'Forest',
            'lat': 0,
            'lon': 0,
            'color': 'RED'
        }

        response = self.client.create_favorite_place(data)
        self._assert_correct_response(data, response)

    def test_lat_empty(self):
        """Проверка передачи пустого параметра в lat"""

        data = {
            'title': 'Forest',
            'lat': '',
            'lon': 10,
            'color': 'RED'
        }

        response = self.client.create_favorite_place(data)
        self._assert_validation_error("Параметр 'lat' должен быть числом", response)

    def test_lat_none(self):
        """Проверка передачи запроса без параметра lat"""

        data = {
            'title': 'Forest',
            'lon': 82.918501,
            'color': 'RED'
        }

        response = self.client.create_favorite_place(data)
        self._assert_validation_error("Параметр 'lat' является обязательным", response)

    # (Bug-3)
    def test_lat_nan(self):
        """Проверка передачи NaN в lat"""

        data = {
            'title': 'Forest',
            'lat': 'NaN',
            'lon': 10,
            'color': 'RED'
        }

        response = self.client.create_favorite_place(data)
        self._assert_validation_error("Параметр 'lat' должен быть числом", response)

    def test_lat_max(self):
        """Проверка передачи максимального значения в lat"""

        data = {
            'title': 'Forest',
            'lat': 90.0,
            'lon': 10,
            'color': 'RED'
        }

        response = self.client.create_favorite_place(data)
        self._assert_correct_response(data, response)

    def test_lat_more_max(self):
        """Проверка передачи значения больше чем максимального в lat"""

        data = {
            'title': 'Forest',
            'lat': 90.00000001,
            'lon': 10,
            'color': 'RED'
        }

        response = self.client.create_favorite_place(data)
        self._assert_validation_error("Параметр 'lat' должен быть не более 90", response)

    def test_lat_min(self):
        """Проверка передачи минимального в lat"""

        data = {
            'title': 'Forest',
            'lat': -90.0000000,
            'lon': 10,
            'color': 'RED'
        }

        response = self.client.create_favorite_place(data)
        self._assert_correct_response(data, response)

    def test_lat_less_min(self):
        """Проверка передачи значения меньше чем минимальное в lat"""

        data = {
            'title': 'Forest',
            'lat': -90.00000001,
            'lon': 10,
            'color': 'RED'
        }

        response = self.client.create_favorite_place(data)
        self._assert_validation_error("Параметр 'lat' должен быть не менее -90", response)

    def test_lat_exponential(self):
        """Проверка передачи экспоненциального числа в lat"""

        data = {
            'title': 'Forest',
            'lat': 0.055e1,
            'lon': 10,
            'color': 'RED'
        }

        response = self.client.create_favorite_place(data)
        self._assert_correct_response(data, response)

    def test_lat_round(self):
        """Проверка округления до 6 знаков в lat"""

        data = {
            'title': 'Forest',
            'lat': 80.12345678,
            'lon': 10,
            'color': 'RED'
        }

        response = self.client.create_favorite_place(data)
        self._assert_correct_response(data, response)

    def test_lat_comma(self):
        """Проверка передачи запятой в lat"""

        data = {
            'title': 'Forest',
            'lat': '80,00001',
            'lon': 10,
            'color': 'RED'
        }

        response = self.client.create_favorite_place(data)
        self._assert_validation_error("Параметр 'lat' должен быть числом", response)

    def test_lat_symbols(self):
        """Проверка передачи символов в lat"""

        data = {
            'title': 'Forest',
            'lat': '%*',
            'lon': 10,
            'color': 'RED'
        }

        response = self.client.create_favorite_place(data)
        self._assert_validation_error("Параметр 'lat' должен быть числом", response)

    def test_lat_rus(self):
        """Проверка передачи кириллицы в lat"""

        data = {
            'title': 'Forest',
            'lat': 'широта',
            'lon': 10,
            'color': 'RED'
        }

        response = self.client.create_favorite_place(data)
        self._assert_validation_error("Параметр 'lat' должен быть числом", response)

    def test_lat_en(self):
        """Проверка передачи латиницы в lat"""

        data = {
            'title': 'Forest',
            'lat': 'latitude',
            'lon': 10,
            'color': 'RED'
        }

        response = self.client.create_favorite_place(data)
        self._assert_validation_error("Параметр 'lat' должен быть числом", response)

    #  (Bug-10)
    def test_lon_infinity(self):
        """Проверка значения infinity в lon"""

        data = {
            'title': 'Forest',
            'lat': 10,
            'lon': 'Infinity',
            'color': 'RED'
        }

        response = self.client.create_favorite_place(data)
        self._assert_validation_error("Параметр 'lon' должен быть числом", response)

    #  (Bug-10)
    def test_lon_minus_infinity(self):
        """Проверка значения -infinity в lon"""

        data = {
            'title': 'Forest',
            'lat': 10,
            'lon': '-Infinity',
            'color': 'RED'
        }

        response = self.client.create_favorite_place(data)
        self._assert_validation_error("Параметр 'lon' должен быть числом", response)

    def test_lon_zero(self):
        """Проверка передачи 0 в lon"""

        data = {
            'title': 'Forest',
            'lat': 50,
            'lon': 0,
            'color': 'RED'
        }

        response = self.client.create_favorite_place(data)
        self._assert_correct_response(data, response)

    def test_lon_empty(self):
        """Проверка передачи пустого параметра в lon"""

        data = {
            'title': 'Forest',
            'lat': 10,
            'lon': '',
            'color': 'RED'
        }

        response = self.client.create_favorite_place(data)
        self._assert_validation_error("Параметр 'lon' должен быть числом", response)


    def test_lon_none(self):
        """Проверка без параметра lon"""

        data = {
            'title': 'Forest',
            'lat': '82.918501',
            'color': 'RED'
        }

        response = self.client.create_favorite_place(data)
        self._assert_validation_error("Параметр 'lon' является обязательным", response)

    # (Bug-3)
    def test_lon_nan(self):
        """Проверка передачи NaN в lon"""

        data = {
            'title': 'Forest',
            'lat': 10,
            'lon': 'NaN',
            'color': 'RED'
        }

        response = self.client.create_favorite_place(data)
        self._assert_validation_error("Параметр 'lon' должен быть числом", response)


    def test_lon_max(self):
        """Проверка передачи максимального значения в lon"""

        data = {
            'title': 'Forest',
            'lat': 20,
            'lon': 180.0000000,
            'color': 'RED'
        }

        response = self.client.create_favorite_place(data)
        self._assert_correct_response(data, response)

    def test_lon_more_max(self):
        """Проверка передачи значения больше чем максимального в lon"""

        data = {
            'title': 'Forest',
            'lat': 20,
            'lon': 180.00000001,
            'color': 'RED'
        }

        response = self.client.create_favorite_place(data)
        self._assert_validation_error("Параметр 'lon' должен быть не более 180", response)

    def test_lon_min(self):
        """Проверка передачи минимального значения в lon"""

        data = {
            'title': 'Forest',
            'lat': 20,
            'lon': -180.0000000,
            'color': 'RED'
        }

        response = self.client.create_favorite_place(data)
        self._assert_correct_response(data, response)

    def test_lon_less_min(self):
        """Проверка передачи значения меньше чем минимальное в lon"""

        data = {
            'title': 'Forest',
            'lat': 20,
            'lon': -180.000001,
            'color': 'RED'
        }

        response = self.client.create_favorite_place(data)
        self._assert_validation_error("Параметр 'lon' должен быть не менее -180", response)

    def test_lon_exponential(self):
        """Проверка передачи экспоненциального числа в lon"""

        data = {
            'title': 'Forest',
            'lat': 10,
            'lon': 0.055e1,
            'color': 'RED'
        }

        response = self.client.create_favorite_place(data)
        self._assert_correct_response(data, response)

    def test_lon_round(self):
        """Проверка округления до 6 знаков в lon"""

        data = {
            'title': 'Forest',
            'lat': 10,
            'lon': 80.12345678,
            'color': 'RED'
        }

        response = self.client.create_favorite_place(data)
        self._assert_correct_response(data, response)

    def test_lon_comma(self):
        """Проверка передачи запятой в lon"""

        data = {
            'title': 'Forest',
            'lat': 12.058,
            'lon': '90,000005',
            'color': 'RED'
        }

        response = self.client.create_favorite_place(data)
        self._assert_validation_error("Параметр 'lon' должен быть числом", response)

    def test_lon_symbols(self):
        """Проверка передачи символов в lon"""

        data = {
            'title': 'Forest',
            'lat': 12.058,
            'lon': '%*',
            'color': 'RED'
        }

        response = self.client.create_favorite_place(data)
        self._assert_validation_error("Параметр 'lon' должен быть числом", response)

    def test_lon_rus(self):
        """Проверка передачи кириллицы в lon"""

        data = {
            'title': 'Forest',
            'lat': 12.058,
            'lon': 'долгота',
            'color': 'RED'
        }

        response = self.client.create_favorite_place(data)
        self._assert_validation_error("Параметр 'lon' должен быть числом", response)

    def test_lon_en(self):
        """Проверка передачи латиницы в lon"""

        data = {
            'title': 'Forest',
            'lat': 12.058,
            'lon': 'longitude',
            'color': 'RED'
        }

        response = self.client.create_favorite_place(data)
        self._assert_validation_error("Параметр 'lon' должен быть числом", response)

    def test_color_GREEN(self):
        """Проверка передачи корректного параметра в color (GREEN)"""

        data = {
            'title': 'Forest',
            'lat': 12.058421,
            'lon': 82.918501,
            'color': 'GREEN'
        }

        response = self.client.create_favorite_place(data)
        self._assert_correct_response(data, response)

    def test_color_RED(self):
        """Проверка передачи корректного параметра в color (RED)"""

        data = {
            'title': 'Forest',
            'lat': 12.058421,
            'lon': 82.918501,
            'color': 'RED'
        }

        response = self.client.create_favorite_place(data)
        self._assert_correct_response(data, response)

    def test_color_YELLOW(self):
        """Проверка передачи корректного параметра в color (YELLOW)"""

        data = {
            'title': 'Forest',
            'lat': 12.058421,
            'lon': 82.918501,
            'color': 'YELLOW'
        }

        response = self.client.create_favorite_place(data)
        self._assert_correct_response(data, response)

    def test_color_BLUE(self):
        """Проверка передачи корректного параметра в color (BLUE)"""

        data = {
            'title': 'Forest',
            'lat': 12.058421,
            'lon': 82.918501,
            'color': 'BLUE'
        }

        response = self.client.create_favorite_place(data)
        self._assert_correct_response(data, response)

    # (Bug-6)
    def test_color_Blue(self):
        """Проверка передачи некорректного параметра в color (Blue)"""

        data = {
            'title': 'Forest',
            'lat': 12.058421,
            'lon': 82.918501,
            'color': 'Blue'
        }

        response = self.client.create_favorite_place(data)
        self._assert_validation_error(
            "Параметр 'color' может быть одним из следующих значений: BLUE, GREEN, RED, YELLOW", response)

    # (Bug-6)
    def test_color_blue(self):
        """Проверка передачи некорректного параметра в color (blue)"""

        data = {
            'title': 'Forest',
            'lat': 12.058421,
            'lon': 82.918501,
            'color': 'blue'
        }

        response = self.client.create_favorite_place(data)
        self._assert_validation_error(
            "Параметр 'color' может быть одним из следующих значений: BLUE, GREEN, RED, YELLOW", response)

    def test_color_negative(self):
        """Проверка передачи некорректного параметра в color (PINK)"""

        data = {
            'title': 'Forest',
            'lat': 12.058421,
            'lon': 82.918501,
            'color': 'PINK'
        }

        response = self.client.create_favorite_place(data)
        self._assert_validation_error(
            "Параметр 'color' может быть одним из следующих значений: BLUE, GREEN, RED, YELLOW", response)

    def test_color_none(self):
        """Проверка отсутствие передачи параметра color """

        data = {
            'title': 'Forest',
            'lat': 12.058421,
            'lon': 82.918501,
        }

        response = self.client.create_favorite_place(data)
        self._assert_correct_response(data, response)

    def test_color_empty(self):
        """Проверка передачи пустого параметра в color """

        data = {
            'title': 'Forest',
            'lat': 12.058421,
            'lon': 82.918501,
            'color': ''
        }

        response = self.client.create_favorite_place(data)
        self._assert_validation_error(
            "Параметр 'color' может быть одним из следующих значений: BLUE, GREEN, RED, YELLOW", response)

    # (Bug-5)
    def test_title_duplicate(self):
        """Проверка уникальности названия """

        data = {
            'title': 'Forest',
            'lat': 12.058421,
            'lon': 82.918501,
            'color': 'BLUE'
        }

        response = self.client.create_favorite_place(data)
        self._assert_correct_response(data, response)

        data = {
            'title': 'Forest',
            'lat': 82.918501,
            'lon': 12.058421,
            'color': 'GREEN'
        }
        response = self.client.create_favorite_place(data)
        # todo: Текст ошибки обсудить
        self._assert_validation_error("Невозможно добавить избранное место с уже существующим названием", response)

    # (Bug-4)
    def test_full_duplicate(self):
        """Проверка уникальности всего запроса """

        data = {
            'title': 'Forest',
            'lat': 12.058421,
            'lon': 82.918501,
            'color': 'BLUE'
        }

        response = self.client.create_favorite_place(data)
        self._assert_correct_response(data, response)
        response = self.client.create_favorite_place(data)
        # todo: Текст ошибки обсудить
        self._assert_validation_error("Данное место уже добавлено в избранное", response)

    def test_id_increment(self):
        """Проверка инкремента id"""

        data = {
            'title': 'Forest',
            'lat': 12.058421,
            'lon': 82.918501,
            'color': 'BLUE'
        }

        response = self.client.create_favorite_place(data)
        self._assert_correct_response(data, response)
        id1 = response.json().get('id')

        data = {
            'title': 'Lake',
            'lat': 19.058421,
            'lon': 81.918501,
            'color': 'BLUE'
        }
        response = self.client.create_favorite_place(data)
        self._assert_correct_response(data, response)
        id2 = response.json().get('id')
        self.assertLess(id1, id2)

    def test_created_at_format(self):
        """Проверка формата даты"""
        data = {
            'title': 'Forest',
            'lat': 12.058421,
            'lon': 82.918501,
            'color': 'BLUE'
        }

        response = self.client.create_favorite_place(data)
        self._assert_correct_response(data, response)
        created_at = response.json().get('created_at')
        try:
            parsed_date = datetime.strptime(created_at, '%Y-%m-%dT%H:%M:%S%z')
            self.assertIsNotNone(parsed_date)
        except ValueError:
            self.fail('Дата не соответствует формату YYYY-MM-DDThh:mm:ss±hh:mm (ISO8601:2004)')

    def test_auth_token(self):
        """Проверка создания токена"""

        auth_token = self.client._get_auth_token()
        self.assertTrue(auth_token.startswith('token'))

    # (Bug-9)
    def test_expiration_token(self):
        """Проверка времени жизни токена"""

        data = {
            'title': 'Forest',
            'lat': 50.123456,
            'lon': 50.123456,
            'color': 'RED'
        }

        auth_token = self.client._get_auth_token()
        sleep(2.5)
        headers = {
            'Content-Type': 'application/x-www-form-urlencoded',
            'Cookie': auth_token
        }
        response = requests.post(self.client.base_url + '/v1/favorites', data=data, headers=headers)
        self.assertEqual(401, response.status_code)


if __name__ == '__main__':
    unittest.main()
