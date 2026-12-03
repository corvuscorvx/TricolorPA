import allure
from selenium.webdriver.common.by import By
from typing import Tuple

from core.browser import Browser
from pages.components.search_in_header import SearchInHeader


class Header:
    GEO_POPUP = (By.CSS_SELECTOR, '.header__geo-notice')
    GEO_SUBMIT_BUTTON = (By.CSS_SELECTOR, '.header__geo-notice a.btn._blue')
    GEO_REJECT_BUTTON = (By.CSS_SELECTOR, '.header__geo-notice a.btn._white_bg')

    LINK_PARTNERS = (By.CSS_SELECTOR, '.header__top-menu [href*="partners"]')
    DROPDOWN_MORE = (By.CSS_SELECTOR, '.header__top-menu .item:has([href*="contacts"]) .sub-head')
    DROPDOWN_BUSINESS = (By.CSS_SELECTOR, '.header__top-menu .item:has([href*="b2b"]) .sub-head')
    LINK_PRIVATE_CLIENTS = (By.CSS_SELECTOR, '.header__top-menu > .item:first-child .link')

    GEO_BUTTON = (By.CSS_SELECTOR, '.header__geo-btn')
    HELP_BUTTON = (By.CSS_SELECTOR, '.header__help')
    SEARCH_BUTTON = (By.CSS_SELECTOR, '.header__search')
    ONLINE_CINEMA_BUTTON = (By.CSS_SELECTOR, '.header ._online-kino a')


    def __init__(self, browser: Browser):
        self.browser = browser
        self.search = SearchInHeader(browser)

    @allure.step('Получить значение текущего ГЕО из хэдэра')
    def get_current_geo(self) -> str:
        return self.browser.get_text(self.GEO_BUTTON).strip()

    @allure.step('Согласиться с автоопределением ГЕО')
    def confirm_auto_geo(self) -> None:
        self.browser.click_element(self.GEO_SUBMIT_BUTTON)
        self.browser.wait_for_element_invisible(self.GEO_POPUP)

    @allure.step('Не соглашаться с автоопределением ГЕО')
    def reject_auto_geo(self) -> None:
        self.browser.click_element(self.GEO_REJECT_BUTTON)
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

    @allure.step('Нажать ссылку "Партнерам"')
    def click_partners_link(self) -> None:
        self.browser.click_element(self.LINK_PARTNERS)

    @allure.step('Выбрать пункт меню со ссылкой "{href_part}" из выпадающего списка')
    def select_top_menu_dropdown_item(self, dropdown_locator: Tuple[str, str], href_part: str) -> None:
        self.browser.hover_element(dropdown_locator)
        item_locator = (By.CSS_SELECTOR, f'.header__top-menu [href*="{href_part}"]')
        self.browser.click_element(item_locator)