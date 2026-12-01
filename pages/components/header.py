import allure
from selenium.webdriver.common.by import By

from core.browser import Browser
from pages.components.search_in_header import SearchInHeader


class Header:
    GEO_POPUP = (By.CSS_SELECTOR, '.header__geo-notice')
    GEO_BUTTON = (By.CSS_SELECTOR, '.header__geo-btn')
    HELP_BUTTON = (By.CSS_SELECTOR, '.header__help')
    SEARCH_BUTTON = (By.CSS_SELECTOR, '.header__search')
    GEO_CORRECT_BUTTON = (By.CSS_SELECTOR, '.header__geo-notice a.btn._blue')
    ONLINE_CINEMA_BUTTON = (By.CSS_SELECTOR, '.header ._online-kino a')
    GEO_INCORRECT_BUTTON = (By.CSS_SELECTOR, '.header__geo-notice a.btn._white_bg')

    def __init__(self, browser: Browser):
        self.browser = browser
        self.search = SearchInHeader(browser)

    @allure.step('Получить значение текущего ГЕО из хэдэра')
    def get_current_geo(self) -> str:
        return self.browser.get_text(self.GEO_BUTTON).strip()

    @allure.step('Согласиться с автоопределением ГЕО')
    def confirm_auto_geo(self) -> None:
        self.browser.click_element(self.GEO_CORRECT_BUTTON)
        self.browser.wait_for_element_invisible(self.GEO_POPUP)

    @allure.step('Не соглашаться с автоопределением ГЕО')
    def reject_auto_geo(self) -> None:
        self.browser.click_element(self.GEO_INCORRECT_BUTTON)
        self.browser.wait_for_element_invisible(self.GEO_POPUP)

    @allure.step('Нажать кнопку "Помощь"')
    def press_help_button(self) -> None:
        self.browser.click_element(self.HELP_BUTTON)

    @allure.step('Нажать кнопку "Онлайн-кинотеатр"')
    def press_online_cinema_button(self) -> None:
        self.browser.click_element(self.ONLINE_CINEMA_BUTTON)

    @allure.step('Нажать кнопку "Поиск"')
    def press_search_button(self) -> None:
        self.browser.click_element(self.SEARCH_BUTTON)

    @allure.step('Нажать кнопку "ГЕО" из хэдэра')
    def press_geo_button(self) -> None:
        self.browser.click_element(self.GEO_BUTTON)
