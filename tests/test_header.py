import allure
import pytest
from pages.components.header import Header


@allure.epic("Шапка сайта (Header)")
@allure.feature("Верхнее меню навигации")
@allure.story("Переход по ссылкам")
@allure.title("Переход по ссылке 'Партнерам'")
@allure.tag("Positive")
def test_header_partners_link(main_page_prepared):
    with allure.step('Нажать на ссылку "Партнерам"'):
        main_page_prepared.header.click_partners_link()

    with allure.step('Проверить переход на страницу для партнеров в новой вкладке'):
        expected_url = "partners"
        main_page_prepared.switch_to_new_tab()
        main_page_prepared.wait_for_url_contains(expected_url)
        current_url = main_page_prepared.get_current_url()
        assert expected_url in current_url, f"Не произошел переход на страницу для партнеров, отображается {current_url}"


@allure.epic("Шапка сайта (Header)")
@allure.feature("Верхнее меню навигации")
@allure.story("Переход по ссылкам")
@allure.title("Переход по пунктам выпадающего списка 'Бизнесу'")
@allure.tag("Positive")
@pytest.mark.parametrize("href_part, expected_url", [
    ("tv", "b2b.tricolor.ru"),
    ("internet", "b2b.tricolor.ru"),
], ids=["business_tv", "business_internet"])
def test_header_business_dropdown(main_page_prepared, href_part, expected_url):
    with allure.step(f'Навести на "Бизнесу" и выбрать пункт "{href_part}"'):
        main_page_prepared.header.select_top_menu_dropdown_item(Header.DROPDOWN_BUSINESS, href_part)

    with allure.step('Проверить отображение в новой вкладке'):
        main_page_prepared.switch_to_new_tab()
        main_page_prepared.wait_for_url_contains(expected_url)
        current_url = main_page_prepared.get_current_url()
        assert expected_url in current_url, f"Ожидался переход на '{expected_url}', но отображается '{current_url}'"


@allure.epic("Шапка сайта (Header)")
@allure.feature("Верхнее меню навигации")
@allure.story("Переход по ссылкам")
@allure.title("Переход по пунктам выпадающего списка 'Ещё'")
@allure.tag("Positive")
@pytest.mark.parametrize("href_part, expected_url, new_tab", [
    ("/contacts/", "/contacts/", False),
    ("/about/?", "/about/", False),
    ("/news/", "/news/", False),
    ("/job/", "/job/", False),
    ("bonus.tricolor.ru", "bonus.tricolor.ru", True),
], ids=["contacts", "about", "news", "career", "bonus"])
def test_header_more_dropdown(main_page_prepared, href_part, expected_url, new_tab):
    with allure.step(f'Навести на "Еще" и выбрать пункт "{href_part}"'):
        main_page_prepared.header.select_top_menu_dropdown_item(Header.DROPDOWN_MORE, href_part)

    with allure.step('Проверить переход на целевую страницу'):
        if new_tab:
            main_page_prepared.switch_to_new_tab()
        main_page_prepared.wait_for_url_contains(expected_url)
        current_url = main_page_prepared.get_current_url()
        assert expected_url in current_url, f"Ожидался переход на '{expected_url}', но отображается '{current_url}'"
