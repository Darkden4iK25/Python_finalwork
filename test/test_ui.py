

import pytest
import allure
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from config import Config


@allure.feature('UI Автоматизация')
class TestUI:
    """Класс содержит основные UI-тесты приложения"""

    @pytest.fixture(autouse=True)
    def setup(self):
        """Инициализация драйвера и открытие главной страницы"""
        self.driver = webdriver.Chrome()
        self.driver.get(Config.BASE_URL)
        self.wait = WebDriverWait(self.driver, 15)
        yield
        self.driver.quit()

    @allure.title('Тест загрузки главной страницы')
    @allure.story('Проверка отображения основного контента')
    @pytest.mark.ui
    def test_main_page_load(self):
        """Проверка корректной загрузки главной страницы"""
        with allure.step('Проверка заголовка страницы'):
            assert 'Главная' in self.driver.title

        with allure.step('Проверка основных элементов'):
            main_content = self.wait.until(EC.visibility_of_element_located(
                (By.ID, 'main-content')))
            assert main_content.is_displayed()

    @allure.title('Тест работы поисковой строки')
    @allure.story('Проверка функционала поиска')
    @pytest.mark.ui
    def test_search_functionality(self):
        """Проверка работы поисковой строки и отображения результатов"""
        search_query = 'фильм'

        with allure.step('Ввод поискового запроса'):
            search_input = self.wait.until(EC.presence_of_element_located(
                (By.ID, 'search-input')))
            search_input.send_keys(search_query)

        with allure.step('Проверка результатов поиска'):
            results = self.wait.until(EC.presence_of_all_elements_located(
                (By.CLASS_NAME, 'search-result')))
            assert len(results) > 0

    @allure.title('Тест авторизации пользователя')
    @allure.story('Проверка работы личного кабинета')
    @pytest.mark.ui
    def test_user_authorization(self):
        """Проверка процесса авторизации пользователя"""
        with allure.step('Открытие формы авторизации'):
            login_button = self.wait.until(EC.element_to_be_clickable(
                (By.ID, 'login-button')))
            login_button.click()

        with allure.step('Заполнение формы входа'):
            email_field = self.wait.until(EC.presence_of_element_located(
                (By.ID, 'email')))
            password_field = self.driver.find_element(By.ID, 'password')
            email_field.send_keys(Config.TEST_USER_EMAIL)
            password_field.send_keys(Config.TEST_USER_PASSWORD)

        with allure.step('Проверка успешной авторизации'):
            submit_button = self.driver.find_element(By.ID, 'submit-login')
            submit_button.click()
            user_profile = self.wait.until(EC.visibility_of_element_located(
                (By.CLASS_NAME, 'user-profile')))
            assert user_profile.is_displayed()

    @allure.title('Тест работы избранного')
    @allure.story('Проверка функционала избранного')
    @pytest.mark.ui
    def test_favorites_functionality(self):
        """Проверка работы списка избранного"""
        with allure.step('Переход в раздел избранного'):
            favorites_button = self.wait.until(EC.element_to_be_clickable(
                (By.ID, 'favorites-button')))
            favorites_button.click()

        with allure.step('Проверка отображения элементов'):
            favorites_list = self.wait.until(EC.presence_of_all_elements_located(
                (By.CLASS_NAME, 'favorite-item')))
            assert len(favorites_list) >= 0


@allure.title('Тест обработки ошибок')
@allure.story('Проверка обработки некорректных данных')
@pytest.mark.ui
def test_error_handling(self):
    """Проверка обработки ошибок и некорректных данных"""
    with allure.step('Проверка пустого поискового запроса'):
        search_input = self.wait.until(EC.presence_of_element_located(
            (By.ID, 'search-input')))
        search_input.send_keys('')
        search_input.submit()

        error_message = self.wait.until(EC.visibility_of_element_located(
            (By.CLASS_NAME, 'error-message')))
        assert 'Введите поисковый запрос' in error_message.text
