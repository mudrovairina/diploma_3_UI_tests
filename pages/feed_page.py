import allure

from locators.main_page_locators import MainPageLocators
from locators.orders_feed_page_locators import FeedPageLocators
from pages.main_page import MainPage


class FeedPage(MainPage):
    """Страница ленты заказов"""

    @allure.step("Переход по клику на «Конструктор»")
    def go_to_constructor(self):
        self.click(MainPageLocators.CONSTRUCTOR_BUTTON)

    @allure.step("Проверяем, что открыт конструктор бургеров")
    def is_constructor_visible(self):
        return self.is_visible(MainPageLocators.MAKE_BURGER_TEXT)

    @allure.step("Получаем значение счётчика заказов: {count_type}")
    def get_count(self, count_type):
        if count_type == 'all':
            return int(self.find(FeedPageLocators.ORDER_COUNTER_TOTAL).text)
        elif count_type == 'today':
            return int(self.find(FeedPageLocators.ORDER_COUNTER_TODAY).text)
        else:
            raise ValueError(f"Unknown count_type: {count_type}")

    @allure.step(
        "Ждём, пока счётчик «Выполнено за всё время» "
        "увеличится от {old_value}"
    )
    def wait_until_orders_counter_increases(self, old_value):
        locator = FeedPageLocators.ORDER_COUNTER_TOTAL
        default_timeout = 10
        return self.wait_for_counter_increase(
            locator,
            old_value,
            timeout=default_timeout
        )

    @allure.step("Получаем номер последнего заказа")
    def get_last_order_number(self, old_text="Все текущие заказы готовы!"):
        return self.wait_until_text_changes_from(
            FeedPageLocators.ORDER_NUMBER_IN_WORK,
            old_text,
            timeout=10
        )
