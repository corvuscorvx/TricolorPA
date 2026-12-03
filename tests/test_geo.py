import allure


@allure.epic("Геолокация")
@allure.feature("Поп-ап автоопределения ГЕО")
@allure.story("Подтверждение автоопределенного ГЕО")
@allure.title("Согласиться с автоопределением ГЕО в поп-апе")
@allure.tag("Positive")
def test_confirm_auto_geo_in_popup(main_page):
    with allure.step("Принять все куки"):
        main_page.accept_cookies()

    with allure.step("Проверка текущего ГЕО в хэдэре"):
        initial_geo = main_page.header.get_current_geo()

    with allure.step("Подтвердить автоопределенное ГЕО"):
        main_page.header.confirm_auto_geo()

    with allure.step("Проверить, что значение ГЕО в хэдэре не изменилось"):
        actual_geo = main_page.header.get_current_geo()
        assert actual_geo == initial_geo, f"Ожидалось '{initial_geo}', отображается '{actual_geo}'"


@allure.epic("Геолокация")
@allure.feature("Поп-ап автоопределения ГЕО")
@allure.story("Отказ от автоопределенного ГЕО")
@allure.title("Отклонить автоопределенное ГЕО и открыть окно выбора")
@allure.tag("Positive")
def test_reject_auto_geo_in_popup(main_page):
    with allure.step("Принять все куки"):
        main_page.accept_cookies()

    with allure.step("Отклонить автоопределнное ГЕО"):
        main_page.header.reject_auto_geo()

    with allure.step("Проверить, что открылось модальное окно выбора ГЕО"):
        main_page.geo_modal.wait_visible_modal()


@allure.epic("Геолокация")
@allure.feature("Модальное окно выбора ГЕО")
@allure.story("Выбор ГЕО из списка популярных")
@allure.title("Изменить ГЕО через панель популярных регионов")
@allure.tag("Positive")
def test_select_popular_geo(main_page_prepared):
    popular_region = "Краснодарский Край"

    with allure.step("Открыть окно выбора ГЕО из хэдэра"):
        main_page_prepared.header.press_geo_button()
        main_page_prepared.geo_modal.wait_visible_modal()

    with allure.step("Выбрать популярный округ"):
        main_page_prepared.geo_modal.select_popular_geo(popular_region)

    with allure.step("Проверить, что в хэдэре отображается выбранное ГЕО"):
        actual_geo = main_page_prepared.header.get_current_geo()
        assert popular_region in actual_geo, f"Ожидалось '{popular_region}', отображается '{actual_geo}'"


@allure.epic("Геолокация")
@allure.feature("Модальное окно выбора ГЕО")
@allure.story("Выбор ГЕО по округу и области")
@allure.title("Изменить ГЕО через выбор округа и области")
@allure.tag("Positive")
def test_select_geo_by_district(main_page_prepared):
    district_name = "Сибирь"
    region_name = "Байконур"

    with allure.step("Открыть окно выбора ГЕО из хэдэра"):
        main_page_prepared.header.press_geo_button()
        main_page_prepared.geo_modal.wait_visible_modal()

    with allure.step(f"Выбор ГЕО: {district_name} {region_name}"):
        main_page_prepared.geo_modal.select_geo_by_district(district_name, region_name)

    with allure.step("Проверить, что в хэдэре отображается выбранное ГЕО"):
        actual_geo = main_page_prepared.header.get_current_geo()
        assert region_name in actual_geo, f"Ожидалось '{region_name}', отображается '{actual_geo}'"


@allure.epic("Геолокация")
@allure.feature("Модальное окно выбора ГЕО")
@allure.story("Закрытие модального окна без выбора")
@allure.title("Закрыть модальное окно выбора ГЕО по крестику")
@allure.tag("Positive")
def test_close_geo_modal(main_page_prepared):
    initial_geo = main_page_prepared.header.get_current_geo()

    with allure.step("Открыть окно выбора ГЕО из хэдэра"):
        main_page_prepared.header.press_geo_button()
        main_page_prepared.geo_modal.wait_visible_modal()

    with allure.step("Закрыть модальное окно ГЕО"):
        main_page_prepared.geo_modal.close()

    with allure.step("Проверить, что ГЕО в хэдэре не изменилось"):
        actual_geo = main_page_prepared.header.get_current_geo()
        assert actual_geo == initial_geo, f"Ожидалось '{initial_geo}', отображается '{actual_geo}'"
