import allure
from selenium.webdriver.common.by import By

from core.browser import Browser


class GeoModal:
    GEO_MODAL = (By.CSS_SELECTOR, '.popup__content .geo-popup')
    CLOSE_BUTTON = (By.CSS_SELECTOR, '.popup__container a.popup-close._inside')

    def __init__(self, browser: Browser):
        self.browser = browser

    @allure.step('Подождать появление модального окна выбора ГЕО')
    def wait_visible_modal(self) -> None:
        self.browser.wait_for_element_visible(self.GEO_MODAL)

    @allure.step('Выбрать ГЕО через округ: {district_name} -> {region_name}')
    def select_geo_by_district(self, district_name: str, region_name: str) -> None:
        self.browser.click_element(self._get_district_locator(district_name))
        self.browser.click_element(self._get_region_locator(region_name))
        self.browser.wait_for_element_invisible(self.GEO_MODAL)

    @allure.step('Выбрать популярное ГЕО: {region_name}')
    def select_popular_geo(self, region_name: str) -> None:
        self.browser.click_element(self._get_popular_region_locator(region_name))
        self.browser.wait_for_element_invisible(self.GEO_MODAL)

    @allure.step('Закрыть модальное окно выбора ГЕО')
    def close(self) -> None:
        self.browser.click_element(self.CLOSE_BUTTON)
        self.browser.wait_for_element_invisible(self.GEO_MODAL)

    @staticmethod
    def _get_popular_region_locator(region_name: str):
        """Локатор популярного региона (сверху)"""
        return By.XPATH, f"//div[contains(@class, 'geo-popup__heads')]//a[normalize-space()='{region_name}']"

    @staticmethod
    def _get_district_locator(district_name: str):
        """Локатор округа (слева)"""
        return By.XPATH, f"//div[contains(@class, 'geo-popup__grid')]//a[contains(@class, 'js--tabs-link') and normalize-space()='{district_name}']"

    @staticmethod
    def _get_region_locator(region_name: str):
        """Локатор области (справа)"""
        return By.XPATH, f"//div[contains(@class, 'geo-popup__grid')]//a[not(contains(@class, 'js--tabs-link')) and normalize-space()='{region_name}']"
