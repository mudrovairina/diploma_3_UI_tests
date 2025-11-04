from selenium.webdriver.common.by import By

class AccountPageLocators:
   FIELD_EMAIL = (By.XPATH, './/input[@type="text"]')
   FIELD_PASSWORD = (By.XPATH, "//input[@type='password' and @name='Пароль']")
   BUTTON_LOG_IN = (By.XPATH, "//button[text()='Войти']")
