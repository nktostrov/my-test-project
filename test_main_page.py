from pages.main_page import MainPage

# Сайт для проекта
BASE_URL = "https://loginom.ru/"


def test_guest_should_see_login_link(browser):
    page = MainPage(browser, BASE_URL)
    page.open()
    page.should_be_login_link()