from selenium.webdriver.common.by import By


class Locators:
    # Кнопка "Войти в аккаунт"
    login_to_account = (By.XPATH, ".//button[text()='Войти в аккаунт']")

    # "Конструктор"
    constructor_button = (By.XPATH, ".//p[text()='Конструктор']")

    # Логотип
    logo = (By.XPATH, ".//div[@class='AppHeader_header__logo__2D0X2']")

    # Кнопка перехода в раздел "Соусы"
    sauces_button = (By.XPATH, ".//span[text()='Соусы']/parent::*")

    # Раздел "Соусы"
    select_sauces = By.XPATH, ".//h2[@class='text text_type_main-medium mb-6 mt-10' and text()='Соусы']"

    # Кнопка перехода в раздел "Булки"
    bun_button = (By.XPATH, ".//span[text()='Булки']/parent::*")

    # Раздел "Булки"
    select_ban = By.XPATH, ".//h2[@class='text text_type_main-medium mb-6 mt-10' and text()='Булки']"

    # Кнопка перехода в раздел "Начинки"
    filling_button = (By.XPATH, ".//span[text()='Начинки']/parent::*")

    # Раздел "Начинки"
    select_filling = By.XPATH, ".//h2[@class='text text_type_main-medium mb-6 mt-10' and text()='Начинки']"

    # Кнопка "Войти"
    enter_button = (By.XPATH, ".//button[text()='Войти']")

    # Ссылка на страницу входа
    enter_link = (By.CLASS_NAME, "Auth_link__1fOlj")

    # Поле ввода "email"
    email_field = (By.XPATH, "//*[text()='Email']/following-sibling::input")

    # Поле ввода "пароль"
    password_field = (By.XPATH, ".//input[@type='password' and @name='Пароль']")

    # Кнопка "Личный кабинет"
    user_profile_button = (By.XPATH, ".//p[text()='Личный Кабинет']")

    # Поле "Имя"
    name_field = (By.XPATH, "//*[text()='Имя']/following-sibling::input")

    # Кнопка "Зарегистрироваться"
    register_button = (By.XPATH, ".//button[text()='Зарегистрироваться']")

    # Сообщение "Некорректный пароль"
    error_message = (By.XPATH, "//*[contains(@class, 'input__error ')]")

    # error_message_exist = (
    #     By.XPATH,
    #     ".//div[@class='Auth_login__3hAey']/p[@class='input__error text_type_main-default']"
    # )

    # Кнопка выхода
    logout_button = (By.XPATH, ".//button[text()='Выход']")

    # Кнопка "Оформить заказ" (После авторизции)
    order_button = By.XPATH, "//button[contains(@class, 'button_button_size_large')]"

