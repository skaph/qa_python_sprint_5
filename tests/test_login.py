from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from locators import Locators
from urls import urls
from data import ValidData


class TestLogin:

    def test_login_valid_email_and_password(self, driver_login):
        """ Проверка входа """

        order_button = driver_login.find_element(*Locators.order_button)
        assert driver_login.current_url == urls.main_page and order_button.text == 'Оформить заказ'

    def test_login_from_button_account(self, driver):
        """ Проверка входа через кноку 'Войти в аккаунт' """

        driver.find_element(*Locators.login_to_account).click()
        WebDriverWait(driver, 3).until(EC.element_to_be_clickable(Locators.enter_button))

        driver.find_element(*Locators.email_field).send_keys(ValidData.login)
        driver.find_element(*Locators.password_field).send_keys(ValidData.password)
        driver.find_element(*Locators.enter_button).click()
        WebDriverWait(driver, 3).until(EC.presence_of_element_located(Locators.order_button))

        order_button = driver.find_element(*Locators.order_button)
        assert driver.current_url == urls.main_page and order_button.text == 'Оформить заказ'

    def test_login_from_personal_account(self, driver):
        """ Проверка входа через кнопку 'Личный Кабинет' """

        driver.find_element(*Locators.user_profile_button).click()
        WebDriverWait(driver, 3).until(EC.element_to_be_clickable(Locators.enter_button))

        driver.find_element(*Locators.email_field).send_keys(ValidData.login)
        driver.find_element(*Locators.password_field).send_keys(ValidData.password)
        driver.find_element(*Locators.enter_button).click()
        WebDriverWait(driver, 3).until(EC.presence_of_element_located(Locators.order_button))

        order_button = driver.find_element(*Locators.order_button)
        assert driver.current_url == urls.main_page and order_button.text == 'Оформить заказ'

    def test_login_registration_form(self, driver):
        """ Проверка входа через кнопку 'Войти' в форме регистрации """
        driver.get(urls.register)

        driver.find_element(*Locators.enter_link).click()
        WebDriverWait(driver, 3).until(EC.element_to_be_clickable(Locators.enter_button))

        driver.find_element(*Locators.email_field).send_keys(ValidData.login)
        driver.find_element(*Locators.password_field).send_keys(ValidData.password)
        driver.find_element(*Locators.enter_button).click()
        WebDriverWait(driver, 3).until(EC.presence_of_element_located(Locators.order_button))

        order_button = driver.find_element(*Locators.order_button)
        assert driver.current_url == urls.main_page and order_button.text == 'Оформить заказ'

    def test_login_forgot_password_form(self, driver):
        """ Проверка входа через кнопку 'Войти' в форме 'Восстановление пароля' """
        driver.get(urls.forgot_password)

        driver.find_element(*Locators.enter_link).click()
        WebDriverWait(driver, 3).until(EC.element_to_be_clickable(Locators.enter_button))

        driver.find_element(*Locators.email_field).send_keys(ValidData.login)
        driver.find_element(*Locators.password_field).send_keys(ValidData.password)
        driver.find_element(*Locators.enter_button).click()
        WebDriverWait(driver, 3).until(EC.presence_of_element_located(Locators.order_button))

        order_button = driver.find_element(*Locators.order_button)
        assert driver.current_url == urls.main_page and order_button.text == 'Оформить заказ'