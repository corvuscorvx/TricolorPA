import allure
import pytest

# TODO: вынести id в env
@allure.epic("Частным клиентам")
@allure.feature("Оплата подписок")
@allure.story("Оплатить подписки по Триколор ID")
@allure.title("Оплата по валидному Триколор ID")
@allure.tag("Positive")
@pytest.mark.parametrize("valid_id", [
    400449000461,
    34044900404702
],
    ids=["12", "14"])
def test_pay_service_valid_id(main_page_prepared, valid_id):
    with allure.step('Ввести ID "{valid_id}"'):
        main_page_prepared.scroll_to_id_area()
        main_page_prepared.input_pay(valid_id)

    with allure.step('Нажать кнопку "Продолжить"'):
        main_page_prepared.click_submit_service_button()

    with allure.step('Проверить переход на странциу оплаты'):
        current_url = main_page_prepared.get_current_url()
        assert "pay" in current_url, f"Не произошел переход на страницу оплаты, отображается {current_url}"



# @allure.epic("Подписки")
# @allure.feature("Проверка подписок")
# @allure.story("Проверить наличие подписок по id")
# @allure.title("Проверка подписок по валидному Триколор ID")
# @allure.tag("Positive")
# def test_check_subscriptions_by_id(main_page):
#     number_id = "40044900046148"
#     expected_result = "Результат проверки"
#
#     with allure.step('Принять все куки'):
#         main_page.accept_cookies()
#
#     with allure.step('Закрыть поп-ап ГЕО'):
#         main_page.geo_popup.confirm_auto_geo()
#
#     with allure.step('Ввести ID "{number_id}" и нажать "Проверить"'):
#         main_page.click_check_subscription_button()
#         main_page.input_id(number_id)
#         main_page.click_check_button()
#
#     with allure.step('Получить результат проверки подписок'):
#         actual_result = main_page.get_id_check_result()
#         assert expected_result in actual_result, f"Ожидалось '{expected_result}', но получили: '{actual_result}'"
#
#
# @allure.epic("Подписки")
# @allure.feature("Проверка подписок")
# @allure.story("Проверить наличие подписок по id")
# @allure.title("Проверка подписок по не валидному Триколор ID")
# @allure.tag("Negative")
# @pytest.mark.parametrize("number_id, expected_error", [
#     ("12345678912340", "Неверный ID"),
#     ("", "Введите ID"),
#     ("12345678912", "Неверный ID"),
#     ("1234567890123", "Неверный ID")
# ],
#                          ids=["non_existent_id", "empty_id", "11_digits", "13_digits"])
# def test_check_subscriptions_by_id_negative(main_page, number_id, expected_error):
#     with allure.step('Принять все куки'):
#         main_page.accept_cookies()
#
#     with allure.step('Закрыть поп-ап ГЕО'):
#         main_page.geo_popup.confirm_auto_geo()
#
#     with allure.step('Ввести некорректный ID "{number_id}" и нажать "Проверить"'):
#         main_page.click_check_subscription_button()
#         main_page.input_id(number_id)
#         main_page.click_check_button()
#
#     with allure.step('Получить сообщение об ошибке валидации'):
#         actual_error = main_page.get_error_invalid_id()
#         assert expected_error in actual_error, f"Ожидали сообщение '{expected_error}', но получили: '{actual_error}'"
#
#
# @allure.epic("Навигация")
# @allure.feature("Онлайн-кинотеатр")
# @allure.story("Переход в кинотеатр из хэдэра")
# @allure.title("Открытие кинотеатра в новой вкладке")
# @allure.tag("Positive")
# def test_redirect_to_online_cinema(main_page):
#     url_part = "kino.tricolor.ru"
#
#     with allure.step('Нажать кнопку онлайн-кинотеатра в хэдэре'):
#         main_page.header.press_online_cinema_button()
#
#     with allure.step('Подождать откртие кинотеатра в новой вкладке'):
#         main_page.wait_for_new_tab_url(url_part)
#
#     with allure.step('Проверить урл в открывшейся вкладке'):
#         current_url = main_page.get_current_url()
#         assert url_part in current_url, f"Ожидали '{url_part}' в текущем URL, но получили '{current_url}'"
