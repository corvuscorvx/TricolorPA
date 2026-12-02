import allure
from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class MainPage(BasePage):
    ID_AREA = (By.CSS_SELECTOR, 'div.main-check-id-form')

    PAY_TAB_BUTTON = (By.CSS_SELECTOR, '.main-check-id-form__switch a[href="#pay"]')
    CHECK_TAB_BUTTON = (By.CSS_SELECTOR, '.main-check-id-form__switch a[href="#check"]')

    PAY_FIELD_ID = (By.CSS_SELECTOR, '[data-id="pay"] input[name="id"]')
    PAY_ERROR_AREA = (By.CSS_SELECTOR, '[data-id="pay"] .form-item__error')
    PAY_SUBMIT_BUTTON = (By.CSS_SELECTOR, '[data-id="pay"] button[type="submit"]')

    CHECK_FIELD_ID = (By.CSS_SELECTOR, '[data-id="check"] input[name="id"]')
    RESULT_ID_POPUP = (By.XPATH, "//div[contains(@class, 'h2') and text()='Результат проверки']")
    CHECK_ERROR_AREA = (By.CSS_SELECTOR, '[data-id="check"] .form-item__error')
    CHECK_SUBMIT_BUTTON = (By.CSS_SELECTOR, '[data-id="check"] button[type="submit"]')



    def scroll_to_id_area(self) -> None:
        self.browser.scroll_to_element(self.ID_AREA)

    @allure.step('Открыть таб "Проверка подписок"')
    def select_check_tab(self) -> None:
        self.browser.scroll_to_element(self.ID_AREA)
        self.browser.click_element(self.CHECK_TAB_BUTTON)

    @allure.step('Открыть таб "Оплата услуг"')
    def select_pay_tab(self) -> None:
        self.browser.scroll_to_element(self.ID_AREA)
        self.browser.click_element(self.PAY_TAB_BUTTON)

    @allure.step('Ввести значение {number_id} в поле для проверки подписок')
    def input_check(self, number_id: str | int) -> None:
        self.browser.send_keys_to_element(self.CHECK_FIELD_ID, number_id)

    @allure.step('Ввести значение {number_id} в поле для оплаты услуг')
    def input_pay(self, number_id: str | int) -> None:
        self.browser.send_keys_to_element(self.PAY_FIELD_ID, number_id)

    @allure.step('Нажать кнопку "Проверить"')
    def click_check_submit_button(self) -> None:
        self.browser.click_element(self.CHECK_SUBMIT_BUTTON)

    @allure.step('Нажать кнопку "Продолжить"')
    def click_pay_submit_button(self) -> None:
        self.browser.click_element(self.PAY_SUBMIT_BUTTON)

    @allure.step('Получить ошибки проверки подписок по id')
    def get_error_invalid_check_id(self) -> str:
        return self.browser.get_text(self.CHECK_ERROR_AREA)

    @allure.step('Получить ошибки оплаты услуг по id')
    def get_error_invalid_pay_id(self) -> str:
        return self.browser.get_text(self.PAY_ERROR_AREA)

    @allure.step('Получить введенное значение из поля оплаты услуг по ID')
    def get_pay_field_value(self) -> str:
        return self.browser.get_attribute(self.PAY_FIELD_ID, "value")

    @allure.step('Получить введенное значение из поля проверки подписок по ID')
    def get_check_field_value(self) -> str:
        return self.browser.get_attribute(self.CHECK_FIELD_ID, "value")

    @allure.step('Получить результат проверки подписок')
    def get_id_check_result(self) -> str:
        return self.browser.get_text(self.RESULT_ID_POPUP)

# TODO: добавить методы по Узнать Триколор ID
