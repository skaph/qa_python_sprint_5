import pytest
import time
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from locators import Locators
from urls import urls
from data import ValidData, InvalidData, NewUser


class TestRegistration:

    def test_registration_correct_data(self, driver):
        """При успешной регистрации перебрасывает на страницу входа"""
        driver.get(urls.register)

        driver.find_element(*Locators.name_field).send_keys(NewUser.name)
        driver.find_element(*Locators.email_field).send_keys(NewUser.login)
        driver.find_element(*Locators.password_field).send_keys(NewUser.password)

        driver.find_element(*Locators.register_button).click()
        WebDriverWait(driver, 3).until(EC.element_to_be_clickable(Locators.enter_button))

        assert driver.current_url == urls.login

    def test_registration_empty_name(self, driver):
        """ При пустом поле Имя ничего не происходит: ошибки и перехода на страницу входа нет """
        driver.get(urls.register)

        driver.find_element(*Locators.email_field).send_keys(InvalidData.login)
        driver.find_element(*Locators.password_field).send_keys(InvalidData.password)

        driver.find_element(*Locators.register_button).click()
        WebDriverWait(driver, 3).until(EC.element_to_be_clickable(Locators.register_button))

        assert driver.current_url == urls.register

    def test_registration_exist_email(self, driver):
        """ При некорректном email появляется ошибка, что пользователь уже существует """
        driver.get(urls.register)

        driver.find_element(*Locators.name_field).send_keys(ValidData.name)
        driver.find_element(*Locators.email_field).send_keys(ValidData.login)
        driver.find_element(*Locators.password_field).send_keys(ValidData.password)

        driver.find_element(*Locators.register_button).click()
        WebDriverWait(driver, 3).until(EC.presence_of_element_located(Locators.error_message))
        error_message = driver.find_element(*Locators.error_message)

        assert error_message.text == 'Такой пользователь уже существует'

    @pytest.mark.parametrize('password', ['1', '12345'])
    def test_login_incorrect_password(self, driver, password):
        """При вводе некорректного пароля, отображает ошибку 'Некорректный пароль'"""
        driver.get(urls.register)

        driver.find_element(*Locators.name_field).send_keys(ValidData.name)
        driver.find_element(*Locators.email_field).send_keys(ValidData.login)
        driver.find_element(*Locators.password_field).send_keys(password)

        driver.find_element(*Locators.register_button).click()
        WebDriverWait(driver, 3).until(EC.presence_of_element_located(Locators.error_message))
        error_message = driver.find_element(*Locators.error_message)

        assert error_message.text == 'Некорректный пароль'
