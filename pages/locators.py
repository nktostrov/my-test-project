from selenium.webdriver.common.by import By


class MainPageLocators:
    # Кнопка ВОЙТИ
    LOGIN_LINK = (By.CSS_SELECTOR, ".lg-menu__link_user")


class LoginPageLocators:
    # Форма входа
    LOGIN_FORM = (By.CSS_SELECTOR, "#user-login-form")

