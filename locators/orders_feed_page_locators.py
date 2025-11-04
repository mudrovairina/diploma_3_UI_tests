from selenium.webdriver.common.by import By


class FeedPageLocators:
    ORDERS_FEED_TEXT = (By.XPATH, "//h1[text()='Лента заказов']")
    ORDER_COUNTER_TOTAL = (
        By.XPATH,
        ".//p[text() = 'Выполнено за все время:']/parent::div/"
        "p[@class = 'OrderFeed_number__2MbrQ text text_type_digits-large']"
    )

    ORDER_COUNTER_TODAY = (
        By.XPATH,
        ".//p[text() = 'Выполнено за сегодня:']/parent::div/"
        "p[@class = 'OrderFeed_number__2MbrQ text text_type_digits-large']"
    )

    ORDER_NUMBER_IN_WORK = (
        By.XPATH,
        ".//ul[@class='OrderFeed_orderListReady__1YFem OrderFeed_orderList__cBvyi']/"
        "li[contains(@class, 'text_type_digits-default') or "
        "contains(@class, 'text text_type_main-small')]"
    )
