import allure

from core.browser import Browser
from selenium.webdriver.common.by import By

from pages.components.header import Header
from pages.components.geo_modal import GeoModal
from pages.components.chat_widget import ChatWidget


class BasePage:
    COOKIES_POPUP = (By.CSS_SELECTOR, '.cookie-popup__container')
    COOKIES_POPUP_BUTTON = (By.CSS_SELECTOR, 'a.js--cookie-success')

    def __init__(self, browser: Browser):
        self.browser = browser
        self.header = Header(browser)
        self.geo_modal = GeoModal(browser)
        self.chat_widget = ChatWidget(browser)

    @allure.step('Принять все куки')
    def accept_cookies(self) -> None:
        self.browser.wait_for_element_visible(self.COOKIES_POPUP)
        self.browser.click_element(self.COOKIES_POPUP_BUTTON)

    @allure.step('Получить текущий URL страницы')
    def get_current_url(self) -> str:
        return self.browser.get_current_url()

    @allure.step('Переключиться на новую вкладку')
    def switch_to_new_tab(self) -> None:
        self.browser.switch_to_new_tab()

    @allure.step("Ожидание загрузки URL, содержащего '{url_part}'")
    def wait_for_url_contains(self, url_part: str) -> None:
        self.browser.wait_for_url_contains(url_part)
