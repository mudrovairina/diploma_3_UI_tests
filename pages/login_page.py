import allure

from locators.account_page_locators import AccountPageLocators
from pages.base_page import BasePage
from urls import LOGIN_PAGE_URL


class LoginPage(BasePage):

    @allure.step("Авторизация пользователя")
    def login_user(self, user_payload):
        self.open(LOGIN_PAGE_URL)
        self.fill(AccountPageLocators.FIELD_EMAIL, user_payload['email'])
        self.fill(AccountPageLocators.FIELD_PASSWORD, user_payload['password'])
        self.click(AccountPageLocators.BUTTON_LOG_IN)
