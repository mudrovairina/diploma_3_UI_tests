import allure
from selenium.common import TimeoutException

from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    """Базовый класс для всех Page Object"""

    def __init__(self, driver):
        self.driver = driver

    @allure.step("Открываем страницу заказа: {url}")
    def open(self, url):
        self.driver.get(url)

    @allure.step("Ищем элемент: {locator}")
    def find(self, locator):
        return WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(locator)
        )

    @allure.step("Ждем, пока элемент станет кликабельным: {locator}")
    def wait_until_clickable(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable(locator)
        )

    @allure.step("Кликаем по элементу: {locator}")
    def click(self, locator, use_js=True):
        element = self.wait_until_clickable(locator)
        if use_js:
            self.driver.execute_script("arguments[0].click();", element)
        else:
            element.click()

    @allure.step("Скроллим до элемента: {locator}")
    def scroll_to(self, locator):
        element = self.find(locator)
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});",
            element
        )

    @allure.step("Заполняем поле {locator} значением: {value}")
    def fill(self, locator, value):
        element = self.find(locator)
        element.clear()
        element.send_keys(value)

    @allure.step("Получаем текущий URL страницы")
    def get_current_url(self):
        return self.driver.current_url

    @allure.step("Проверяем видимость элемента: {locator}")
    def is_visible(self, locator):
        try:
            return WebDriverWait(self.driver, 10).until(
                EC.visibility_of_element_located(locator)
            )
        except TimeoutException:
            return False

    @allure.step("Ждем, пока элемент станет невидимым: {locator}")
    def wait_until_invisible(self, locator, timeout=10):
        try:
            return WebDriverWait(self.driver, timeout).until(
                EC.invisibility_of_element_located(locator)
            )
        except TimeoutException:
            return False

    @allure.step("Перетаскиваем элемент из {source_locator} в {target_locator}")
    def drag_and_drop(self, source_locator, target_locator):
        """Drag & Drop через JS — работает и в Chrome, и в Firefox."""
        element_from = self.find(source_locator)
        element_to = self.find(target_locator)

        self.driver.execute_script("""
                var source = arguments[0];
                var target = arguments[1];
                var evt = document.createEvent("DragEvent");
                evt.initMouseEvent("dragstart", true, true, window);
                source.dispatchEvent(evt);
                evt = document.createEvent("DragEvent");
                evt.initMouseEvent("dragenter", true, true, window);
                target.dispatchEvent(evt);
                evt = document.createEvent("DragEvent");
                evt.initMouseEvent("dragover", true, true, window);
                target.dispatchEvent(evt);
                evt = document.createEvent("DragEvent");
                evt.initMouseEvent("drop", true, true, window);
                target.dispatchEvent(evt);
                evt = document.createEvent("DragEvent");
                evt.initMouseEvent("dragend", true, true, window);
                source.dispatchEvent(evt);
            """, element_from, element_to)

    @allure.step("Ждем, пока текст элемента {locator} изменится с {old_text}")
    def wait_until_text_changes_from(self, locator, old_text, timeout=10):
        try:
            return WebDriverWait(self.driver, timeout).until(
                lambda driver: driver.find_element(*locator).text.strip() != old_text
                               and driver.find_element(*locator).text.strip()
            )
        except TimeoutException:
            raise TimeoutException(
                f"Текст элемента {locator} не изменился с '{old_text}' за {timeout} секунд"
            )

    @allure.step("Ждём, пока счётчик {locator} увеличится от {old_value}")
    def wait_for_counter_increase(self, locator, old_value, timeout=15):
        try:
            return WebDriverWait(self.driver, timeout).until(
                lambda driver: (new_value := int(driver.find_element(*locator).text)) > old_value
                               and new_value
            )
        except TimeoutException:
            raise TimeoutException(
                f"Счётчик {locator} не увеличился с {old_value} за {timeout} секунд"
            )
