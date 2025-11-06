import allure
import pytest

from locators.main_page_locators import MainPageLocators
from pages.feed_page import FeedPage
from pages.main_page import MainPage
from urls import MAIN_PAGE_URL, FEED_PAGE_URL


@allure.suite("Главная страница")
@allure.sub_suite("Конструктор бургеров")
class TestMainPage:

    @allure.title("Переход по клику на «Конструктор»")
    @allure.description(
        "Проверяем, что после клика на 'Конструктор' "
        "отображается текст 'Соберите бургер'"
    )
    def test_go_to_constructor(self, driver):
        feed_page = FeedPage(driver)
        feed_page.open(FEED_PAGE_URL)
        feed_page.go_to_constructor()
        constructor_visible = feed_page.is_constructor_visible()
        current_url = feed_page.get_current_url()

        assert constructor_visible, "После клика на 'Конструктор' не появился заголовок 'Соберите бургер'"
        assert MAIN_PAGE_URL in current_url, f"URL не соответствует ожидаемому: {current_url}"

    @allure.title("Переход по клику на раздел «Лента заказов»")
    @allure.description(
        "Проверяем, что после клика на 'Лента заказов' "
        "отображается текст 'Лента заказов' и корректный URL"
    )
    def test_go_to_feed(self, driver):
        main_page = MainPage(driver)
        main_page.open(MAIN_PAGE_URL)
        main_page.go_to_feed()
        feed_visible = main_page.is_feed_visible()
        current_url = main_page.get_current_url()

        assert feed_visible, "После клика на 'Лента заказов' не появился заголовок 'Лента заказов'"
        assert FEED_PAGE_URL in current_url, f"Ожидали URL {FEED_PAGE_URL}, но получили {current_url}"

    @allure.title("Появление модального окна при клике на ингредиент")
    @pytest.mark.parametrize("ingredient_locator", [
        MainPageLocators.FIRST_BUN,
        MainPageLocators.FIRST_SAUCE,
        MainPageLocators.FIRST_FILLING
    ])
    def test_ingredient_modal_appears(self, driver, ingredient_locator):
        main_page = MainPage(driver)
        main_page.open(MAIN_PAGE_URL)

        modal_visible = main_page.open_ingredient_modal(
            ingredient_locator,
            MainPageLocators.INGREDIENT_MODAL_TITLE
        )

        assert modal_visible, "Модальное окно ингредиента не появилось"

    @allure.title("Закрытие модального окна ингредиента кликом по крестику")
    @pytest.mark.parametrize("ingredient_locator", [
        MainPageLocators.FIRST_BUN,
        MainPageLocators.FIRST_SAUCE,
        MainPageLocators.FIRST_FILLING
    ])
    def test_ingredient_modal_close(self, driver, ingredient_locator):
        main_page = MainPage(driver)
        main_page.open(MAIN_PAGE_URL)

        # Открываем модальное окно
        main_page.open_ingredient_modal(
            ingredient_locator,
            MainPageLocators.INGREDIENT_MODAL_TITLE
        )

        # Закрываем модальное окно
        modal_closed = main_page.close_modal(
            MainPageLocators.MODAL_CLOSE_BUTTON,
            MainPageLocators.INGREDIENT_MODAL_TITLE
        )

        assert modal_closed, "Модальное окно не закрылось"

    @allure.title(
        "Проверка увеличения счетчика ингредиента "
        "при добавлении в заказ"
    )
    @pytest.mark.parametrize("ingredient_locator, increment", [
        (MainPageLocators.FIRST_BUN, 2),  # булка +2
        (MainPageLocators.FIRST_SAUCE, 1),  # соус +1
        (MainPageLocators.FIRST_FILLING, 1),  # начинка +1
    ])
    def test_ingredient_counter_increases(
            self,
            driver,
            ingredient_locator,
            increment):
        main_page = MainPage(driver)
        main_page.open(MAIN_PAGE_URL)

        before_count = main_page.get_ingredient_counter(ingredient_locator)
        main_page.add_ingredient_to_order(ingredient_locator)
        after_count = main_page.get_ingredient_counter(ingredient_locator)

        with allure.step(
                f"Проверяем, что счетчик увеличился с {before_count} "
                f"до {before_count + increment}"
        ):
            assert after_count == before_count + increment, (
                f"Счетчик после добавления должен быть {before_count + increment}, "
                f"а получили: {after_count}"
            )
