from locators import Locators


class TestConstructorContainer:

    def test_go_to_sauces(self, driver_login):
        """Проверка выбора раздела Соусы"""
        driver_login.find_element(*Locators.constructor_button).click()
        driver_login.find_element(*Locators.sauces_button).click()
        select_sauces = driver_login.find_element(*Locators.select_sauces)

        assert select_sauces.text == 'Соусы'

    def test_go_to_filling(self, driver_login):
        """Проверка выбора раздела Начинки"""
        driver_login.find_element(*Locators.constructor_button).click()
        driver_login.find_element(*Locators.filling_button).click()
        select_filling = driver_login.find_element(*Locators.select_filling)

        assert select_filling.text == 'Начинки'

    def test_constructor_go_to_bun_scroll_to_bun(self, driver_login):
        """Проверка выбора раздела Булки"""
        driver_login.find_element(*Locators.constructor_button).click()
        driver_login.find_element(*Locators.sauces_button).click()
        driver_login.find_element(*Locators.bun_button).click()
        select_ban = driver_login.find_element(*Locators.select_ban)

        assert select_ban.text == 'Булки'
