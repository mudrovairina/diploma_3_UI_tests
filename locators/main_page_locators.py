from selenium.webdriver.common.by import By


class MainPageLocators:
    CONSTRUCTOR_BUTTON = (
        By.XPATH,
        "//a[contains(text(), 'Конструктор') or .//p[text()='Конструктор']]"
    )
    ORDERS_FEED_BUTTON = (By.XPATH, ".//p[contains(text(), 'Лента Заказов')]")
    MAKE_BURGER_TEXT = (By.XPATH, "//h1[text()='Соберите бургер']")

    FIRST_BUN = (By.XPATH, "//p[contains(text(), 'булка')]")
    FIRST_SAUCE = (By.XPATH, "//p[contains(text(), 'Соус')]")
    FIRST_FILLING = (
        By.XPATH,
        "//p[text()='Мясо бессмертных моллюсков Protostomia']"
    )

    INGREDIENT_MODAL_TITLE = (
        By.XPATH,
        "//h2[contains(text(),'Детали ингредиента')]"
    )
    MODAL_CLOSE_BUTTON = (
        By.XPATH,
        "//button[contains(@class, 'Modal_modal__close')]"
    )

    ORDER_AREA = (
        By.XPATH,
        ".//div[@class='constructor-element constructor-element_pos_top']"
    )
    INGREDIENT_COUNTER = (
        By.XPATH,
        ".//p[@class='counter_counter__num__3nue1']"
    )

    ORDER_BUTTON = (By.XPATH, ".//button[text() = 'Оформить заказ']")
    ORDER_MODAL_NUMBER = (
        By.XPATH,
        "//h2[contains(@class, 'Modal_modal__title') "
        "and contains(@class, 'text_type_digits-large')]"
    )

    MODAL_OVERLAY = (By.CLASS_NAME, "Modal_modal_overlay__x2ZCr")
