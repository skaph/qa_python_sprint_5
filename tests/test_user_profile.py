from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from locators import Locators
from urls import urls


class TestUserProfile:

    def test_open_user_profile_form(self, driver_login):
        """ Проверка открытия личного кабинета """
        driver_login.find_element(*Locators.user_profile_button).click()

        WebDriverWait(driver_login, 3).until(EC.element_to_be_clickable(Locators.logout_button))
        current_url = driver_login.current_url
        assert current_url == urls.profile

    def test_click_constructor_button(self, driver_login):
        """ Переход из личного кабинета в конструктор """

        driver_login.find_element(*Locators.user_profile_button).click()
        driver_login.find_element(*Locators.constructor_button).click()
        WebDriverWait(driver_login, 3).until(EC.element_to_be_clickable(Locators.bun_button))

        current_url = driver_login.current_url
        assert current_url == urls.main_page

    def test_click_logo_button(self, driver_login):
        """ Переход из личного кабинета в конструктор при нажатии на логотип """

        driver_login.find_element(*Locators.user_profile_button).click()
        driver_login.find_element(*Locators.logo).click()
        WebDriverWait(driver_login, 3).until(EC.element_to_be_clickable(Locators.bun_button))

        current_url = driver_login.current_url
        assert current_url == urls.main_page

    def test_click_logout_button(self, driver_login):
        """ Выход из аккаунта """

        driver_login.find_element(*Locators.user_profile_button).click()
        WebDriverWait(driver_login, 3).until(EC.element_to_be_clickable(Locators.logout_button))

        driver_login.find_element(*Locators.logout_button).click()
        WebDriverWait(driver_login, 3).until(EC.element_to_be_clickable(Locators.enter_button))

        login_button = driver_login.find_element(*Locators.enter_button)
        assert driver_login.current_url == urls.login
