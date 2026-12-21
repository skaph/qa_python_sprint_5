from selenium.webdriver.common.by import By


class Locators:
    # Кнопка "Войти в аккаунт"
    login_to_account = (By.XPATH, ".//button[text()='Войти в аккаунт']")

    # "Конструктор"
    constructor_button = (By.XPATH, ".//p[text()='Конструктор']")

    # Логотип
    logo = (By.XPATH, ".//div[@class='AppHeader_header__logo__2D0X2']")

    # Кнопка перехода в раздел "Соусы"
    sauces_button = (
        By.CSS_SELECTOR,
        "#root > div > main > section.BurgerIngredients_ingredients__1N8v2 > div:nth-child(2) > div:nth-child(2) > span"
    )

    # Раздел выбран
    select_tab = (
        By.CSS_SELECTOR,
        "#root > div > main > section.BurgerIngredients_ingredients__1N8v2 > div:nth-child(2) > div.tab_tab__1SPyG.tab_tab_type_current__2BEPc.pt-4.pr-10.pb-4.pl-10.noselect > span",
    )

    # Кнопка перехода в раздел "Булки"
    bun_button = (
        By.CSS_SELECTOR,
        "#root > div > main > section.BurgerIngredients_ingredients__1N8v2 > div:nth-child(2) > div:nth-child(1) > span"
    )

    # Кнопка перехода в раздел "Начинки"
    filling_button = (
        By.CSS_SELECTOR,
        "#root > div > main > section.BurgerIngredients_ingredients__1N8v2 > div:nth-child(2) > div:nth-child(3) > span"
    )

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

