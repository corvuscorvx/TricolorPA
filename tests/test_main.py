import allure
import pytest


# TODO: вынести id в env
@allure.epic("Частным клиентам")
@allure.feature("Оплата подписок")
@allure.story("Оплатить подписки по Триколор ID")
@allure.title("Оплата по валидному Триколор ID")
@allure.tag("Positive")
@pytest.mark.parametrize("valid_id", [
    311308601822,
    34044900404702
],
                         ids=["12", "14"])
def test_pay_service_valid_id(main_page_prepared, valid_id):
    with allure.step('Открыть таб "Оплата услуг"'):
        main_page_prepared.select_pay_tab()

    with allure.step(f'Ввести ID "{valid_id}"'):
        main_page_prepared.input_pay(valid_id)

    with allure.step('Нажать кнопку "Продолжить"'):
        main_page_prepared.click_pay_submit_button()

    with allure.step('Проверить переход на страницу оплаты'):
        url = "pay.tricolor.ru"
        main_page_prepared.switch_to_new_tab()
        main_page_prepared.wait_for_url_contains(url)
        current_url = main_page_prepared.get_current_url()

        assert url in current_url, f"Не произошел переход на страницу оплаты, отображается {current_url}"


@allure.epic("Частным клиентам")
@allure.feature("Оплата подписок")
@allure.story("Оплатить подписки по Триколор ID")
@allure.title("Оплата по невалидному Триколор ID")
@allure.tag("Negative")
@pytest.mark.parametrize("invalid_id, expected_error", [
    (12345678912340, "Неверный ID"),
    ("", "Введите ID"),
    (12345678912, "Неверный ID"),
    (1234567890123, "Неверный ID")
],
                         ids=["non_existent_id", "empty_id", "11_digits", "13_digits"])
def test_pay_service_invalid_id(main_page_prepared, invalid_id, expected_error):
    with allure.step('Открыть таб "Оплата услуг"'):
        main_page_prepared.select_pay_tab()

    with allure.step(f'Ввести ID "{invalid_id}"'):
        main_page_prepared.input_pay(invalid_id)

    with allure.step('Нажать кнопку "Продолжить"'):
        main_page_prepared.click_pay_submit_button()

    with allure.step('Получить сообщение об ошибке валидации'):
        actual_error = main_page_prepared.get_error_invalid_pay_id()
        assert expected_error in actual_error, f"Ожидали сообщение '{expected_error}', но получили: '{actual_error}'"


@allure.epic("Частным клиентам")
@allure.feature("Оплата подписок")
@allure.story("Оплатить подписки по Триколор ID")
@allure.title("Ограничение ввода в поле Триколор ID (маска)")
@allure.tag("Negative")
@pytest.mark.parametrize("raw_input, expected_value", [
    ("abc!@#$%^&*()", ""),
    ("123456789012345", "12345678901234"),
    ("123abc456!@#", "123456")
],
                         ids=["letters_and_symbols", "15_digits", "mixed_input"])
def test_pay_field_mask_restrictions(main_page_prepared, raw_input, expected_value):
    with allure.step('Открыть таб "Оплата услуг"'):
        main_page_prepared.select_pay_tab()

    with allure.step(f'Ввести значение "{raw_input}" в поле ID'):
        main_page_prepared.input_pay(raw_input)

    with allure.step(f'Проверить, что в поле отображается "{expected_value}"'):
        actual_value = main_page_prepared.get_pay_field_value()
        assert actual_value == expected_value, f"Ожидалось '{expected_value}', но в поле '{actual_value}'"


@allure.epic("Частным клиентам")
@allure.feature("Проверка подписок")
@allure.story("Посмотреть подписки по Триколор ID")
@allure.title("Посмотреть по валидному Триколор ID")
@allure.tag("Positive")
@pytest.mark.parametrize("valid_id", [
    311308601822,
    34044900404702
],
                         ids=["12", "14"])
def test_check_subscriptions_by_id(main_page_prepared, valid_id):
    expected_result = "Результат проверки"

    with allure.step('Открыть таб "Проверка подписок"'):
        main_page_prepared.select_check_tab()

    with allure.step(f'Ввести ID "{valid_id}"'):
        main_page_prepared.input_check(valid_id)

    with allure.step('Нажать кнопку "Проверить"'):
        main_page_prepared.click_check_submit_button()

    with allure.step('Получить результат проверки подписок'):
        actual_result = main_page_prepared.get_id_check_result()
        assert expected_result in actual_result, f"Ожидалось '{expected_result}', но получили: '{actual_result}'"


@allure.epic("Частным клиентам")
@allure.feature("Проверка подписок")
@allure.story("Посмотреть подписки по Триколор ID")
@allure.title("Посмотреть по невалидному Триколор ID")
@allure.tag("Negative")
@pytest.mark.parametrize("invalid_id, expected_error", [
    (12765876912340, "Неверный ID"),
    ("", "Введите ID"),
    (12347345212, "Неверный ID"),
    (1239286490123, "Неверный ID")
],
                         ids=["non_existent_id", "empty_id", "11_digits", "13_digits"])
def test_check_subscriptions_invalid_id(main_page_prepared, invalid_id, expected_error):
    with allure.step('Открыть таб "Проверка подписок"'):
        main_page_prepared.select_check_tab()

    with allure.step(f'Ввести ID "{invalid_id}"'):
        main_page_prepared.input_check(invalid_id)

    with allure.step('Нажать кнопку "Проверить"'):
        main_page_prepared.click_check_submit_button()

    with allure.step('Получить сообщение об ошибке валидации'):
        actual_error = main_page_prepared.get_error_invalid_check_id()
        assert expected_error in actual_error, f"Ожидали сообщение '{expected_error}', но получили: '{actual_error}'"


@allure.epic("Частным клиентам")
@allure.feature("Проверка подписок")
@allure.story("Посмотреть подписки по Триколор ID")
@allure.title("Ограничение ввода в поле Триколор ID (маска)")
@allure.tag("Negative")
@pytest.mark.parametrize("raw_input, expected_value", [
    ("#$%abc!@^&*()", ""),
    ("456789123012345", "45678912301234"),
    ("56!@#123abc4", "561234")
],
                         ids=["letters_and_symbols", "15_digits", "mixed_input"])
def test_check_field_mask_restrictions(main_page_prepared, raw_input, expected_value):
    with allure.step('Открыть таб "Проверка подписок"'):
        main_page_prepared.select_check_tab()

    with allure.step(f'Ввести значение "{raw_input}" в поле ID'):
        main_page_prepared.input_check(raw_input)

    with allure.step(f'Проверить, что в поле отображается "{expected_value}"'):
        actual_value = main_page_prepared.get_check_field_value()
        assert actual_value == expected_value, f"Ожидалось '{expected_value}', но в поле '{actual_value}'"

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
