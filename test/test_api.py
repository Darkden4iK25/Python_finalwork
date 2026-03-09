

import pytest
import requests
from requests.exceptions import HTTPError
from config import Config

BASE_URL = Config.API_BASE_URL
HEADERS = {
    'Content-Type': 'application/json',
    'Authorization': f'Bearer {Config.API_TOKEN}'
}


class TestAPIAutomation:
    """Класс содержит основные API-тесты приложения"""

    @pytest.mark.api
    def test_get_main_page_data(self):
        """Проверка получения основных данных с главной страницы"""
        url = f"{BASE_URL}/main"

        response = requests.get(url, headers=HEADERS)
        response.raise_for_status()

        data = response.json()
        assert response.status_code == 200
        assert 'content' in data
        assert 'sections' in data

    @pytest.mark.api
    def test_search_api(self):
        """Проверка работы API поиска"""
        url = f"{BASE_URL}/search"
        params = {'query': 'фильм'}

        response = requests.get(url, headers=HEADERS, params=params)
        response.raise_for_status()

        data = response.json()
        assert response.status_code == 200
        assert len(data) > 0
        assert 'results' in data

    @pytest.mark.api
    def test_user_authorization(self):
        """Проверка авторизации пользователя через API"""
        url = f"{BASE_URL}/auth/login"
        payload = {
            'email': Config.TEST_USER_EMAIL,
            'password': Config.TEST_USER_PASSWORD
        }

        response = requests.post(url, json=payload, headers=HEADERS)
        response.raise_for_status()

        data = response.json()
        assert response.status_code == 200
        assert 'token' in data
        assert 'user_id' in data

    @pytest.mark.api
    def test_favorites_api(self):
        """Проверка работы API избранного"""
        url = f"{BASE_URL}/favorites"

        # Проверка получения списка избранного
        response = requests.get(url, headers=HEADERS)
        response.raise_for_status()
        data = response.json()
        assert response.status_code == 200

        # Проверка добавления в избранное
        add_url = f"{url}/add"
        payload = {'item_id': 123}
        add_response = requests.post(add_url, json=payload, headers=HEADERS)
        add_response.raise_for_status()
        assert add_response.status_code == 201

        # Проверка удаления из избранного
        remove_url = f"{url}/remove"
        remove_response = requests.delete(remove_url, json=payload, headers=HEADERS)
        remove_response.raise_for_status()
        assert remove_response.status_code == 204

    @pytest.mark.api
    def test_error_handling(self):
        """Проверка обработки ошибок API"""
        url = f"{BASE_URL}/nonexistent-endpoint"

        try:
            response = requests.get(url, headers=HEADERS)
            response.raise_for_status()
        except HTTPError as e:
            assert e.response.status_code == 404
            error_data = e.response.json()
            assert 'error' in error_data
            assert 'message' in error_data

    @pytest.fixture(autouse=True)
    def setup(self):
        """Подготовка окружения для тестов"""
        yield
        # Здесь можно добавить очистку после тестов, если необходимо
