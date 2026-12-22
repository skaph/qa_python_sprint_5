import pytest
from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from urls import urls
from locators import Locators
from data import ValidData


@pytest.fixture(scope='function')
def driver():
    chrome_options = webdriver.ChromeOptions()
    driver = webdriver.Chrome(options=chrome_options)
    driver.set_window_size(1920, 1080)
    driver.get(urls.main_page)
    yield driver
    driver.quit()


@pytest.fixture
def driver_login(driver):
    driver.get(urls.login)
    driver.find_element(*Locators.email_field).send_keys(ValidData.login)
    driver.find_element(*Locators.password_field).send_keys(ValidData.password)
    driver.find_element(*Locators.enter_button).click()
    WebDriverWait(driver, 3).until(EC.presence_of_element_located(Locators.order_button))
    return driver
