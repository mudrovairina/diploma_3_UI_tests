import allure
import pytest

from locators.main_page_locators import MainPageLocators
from pages.feed_page import FeedPage
from pages.login_page import LoginPage
from pages.main_page import MainPage
from urls import FEED_PAGE_URL


@allure.suite("Раздел 'Лента заказов'")
@allure.sub_suite("Проверка счетчиков и отображения заказов")
class TestOrdersFeedPage:

    @pytest.mark.parametrize(
        "get_count_method, description",
        [
            (FeedPage.get_total_count, "total orders"),
            (FeedPage.get_today_count, "today's orders")
        ]
    )
    @allure.title("Проверка увеличения счётчика после создания заказа")
    @allure.description("""
        1. Открываем ленту заказов и получаем текущее значение счётчика.
        2. Входим в систему.
        3. Добавляем ингредиенты и оформляем заказ.
        4. Закрываем модальное окно с номером заказа.
        5. Проверяем, что счётчик увеличился.
        """)
    def test_orders_counter_increases(
            self, driver, user_registration, get_count_method, description
    ):
        user, _ = user_registration

        login_page = LoginPage(driver)
        main_page = MainPage(driver)
        feed_page = FeedPage(driver)

        feed_page.open(FEED_PAGE_URL)
        count_before = get_count_method(feed_page)

        login_page.login_user(user)

        main_page.wait_until_clickable(MainPageLocators.FIRST_BUN)
        main_page.add_ingredient_to_order(MainPageLocators.FIRST_BUN)
        main_page.click(MainPageLocators.ORDER_BUTTON)

        main_page.close_modal(
            MainPageLocators.MODAL_CLOSE_BUTTON,
            MainPageLocators.ORDER_MODAL_NUMBER,
            overlay_locator=MainPageLocators.MODAL_OVERLAY
        )

        feed_page.open(FEED_PAGE_URL)
        count_after = feed_page.wait_until_orders_counter_increases(count_before)

        with allure.step(f"Проверяем, что счётчик '{description}' увеличился"):
            assert count_after > count_before, (
                f"Счётчик '{description}' не увеличился: "
                f"было {count_before}, стало {count_after}"
            )

    @allure.title("Проверка появления нового заказа в разделе «В работе»")
    @allure.description("""
    1. Логинимся.
    2. Добавляем ингредиенты и оформляем заказ.
    3. Получаем номер заказа из модального окна.
    4. Закрываем модальное окно.
    5. Переходим в ленту заказов.
    6. Проверяем, что новый заказ появился в разделе 'В работе'.
    """)
    def test_order_appears_in_work(self, driver, user_registration):
        user, _ = user_registration

        login_page = LoginPage(driver)
        main_page = MainPage(driver)
        feed_page = FeedPage(driver)

        login_page.login_user(user)
        main_page.wait_until_clickable(MainPageLocators.FIRST_BUN)
        main_page.add_ingredient_to_order(MainPageLocators.FIRST_BUN)
        main_page.click(MainPageLocators.ORDER_BUTTON)

        order_number = main_page.get_order_number_from_modal(
            MainPageLocators.ORDER_MODAL_NUMBER,
            overlay_locator=MainPageLocators.MODAL_OVERLAY
        )

        main_page.close_modal(
            MainPageLocators.MODAL_CLOSE_BUTTON,
            MainPageLocators.ORDER_MODAL_NUMBER,
            overlay_locator=MainPageLocators.MODAL_OVERLAY
        )

        feed_page.open(FEED_PAGE_URL)
        last_order_number = feed_page.get_last_order_number()

        with allure.step(
                "Проверяем, что новый заказ появился в разделе 'В работе'"
        ):
            assert last_order_number == order_number, (
                f"Ожидали увидеть заказ {order_number}, "
                f"но увидели {last_order_number}"
            )
