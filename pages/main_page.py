import allure
from selenium.webdriver.common.by import By

from locators.main_page_locators import MainPageLocators
from locators.orders_feed_page_locators import FeedPageLocators
from pages.base_page import BasePage


class MainPage(BasePage):
    """Главная страница сайта"""

    @allure.step("Переход по клику на «Лента заказов»")
    def go_to_feed(self):
        self.click(MainPageLocators.ORDERS_FEED_BUTTON)

    @allure.step("Проверяем, что отображается Лента заказов")
    def is_feed_visible(self):
        return self.is_visible(FeedPageLocators.ORDERS_FEED_TEXT)

    @allure.step("Кликаем на ингредиент для отображения деталей")
    def open_ingredient_modal(self, ingredient_locator, modal_locator):
        self.scroll_to(ingredient_locator)
        self.click(ingredient_locator)
        return self.is_visible(modal_locator)

    @allure.step("Закрываем всплывающее окно с деталями")
    def close_modal(
            self,
            close_button_locator,
            modal_locator,
            overlay_locator=None
    ):
        element = self.wait_until_clickable(close_button_locator)
        self.driver.execute_script("arguments[0].click();", element)

        if overlay_locator:
            self.wait_until_invisible(overlay_locator)

        return self.wait_until_invisible(modal_locator)

    @allure.step("Добавляем ингредиент в заказ")
    def add_ingredient_to_order(self, ingredient_locator):
        self.scroll_to(ingredient_locator)
        self.scroll_to(MainPageLocators.ORDER_AREA)
        self.drag_and_drop(ingredient_locator, MainPageLocators.ORDER_AREA)

    @allure.step("Получаем значение счетчика ингредиента")
    def get_ingredient_counter(self, ingredient_locator):
        try:
            container = self.find(ingredient_locator).find_element(By.XPATH, "./..")
            counter = container.find_element(*MainPageLocators.INGREDIENT_COUNTER)
            return int(counter.text)
        except Exception:
            return 0


    @allure.step("Получаем номер заказа из модального окна")
    def get_order_number_from_modal(
            self,
            number_locator,
            overlay_locator=None,
            timeout=10
    ):
        if overlay_locator:
            self.wait_until_invisible(overlay_locator)

        # ждем изменения номера заказа с временного "9999" на настоящий
        return self.wait_until_text_changes_from(
            number_locator,
            old_text="9999",
            timeout=timeout
        )
