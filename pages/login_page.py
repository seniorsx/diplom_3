import allure
from pages.base_page import BasePage
from urls import Urls
from locators.login_page_locators import LoginPageLocators as LP
from locators.constructor_page_locators import ConstructorPageLocators as CP

class LoginPage(BasePage):
    @allure.step('Открыть форму авторизации в системе')
    def navigate_to_login_page(self):
        self.navigate_to_url(Urls.LOGIN_PAGE)

    @allure.step('Выполнить полную авторизацию пользователя')
    def perform_user_authentication(self, user_credentials):
        self.navigate_to_login_page()
        self.enter_email_address(user_credentials["email"])
        self.enter_user_password(user_credentials["password"])
        self.submit_login_form()
        self.wait_for_page_load_completion(CP.PERSONAL_ACCOUNT_BUTTON)

    @allure.step('Ожидать завершение загрузки страницы входа')
    def wait_for_login_page_load(self):
        self.wait_for_page_load_completion(LP.LOGIN_BUTTON)

    @allure.step('Ввести адрес электронной почты в форму')
    def enter_email_address(self, email):
        self.wait_for_element_visibility(LP.EMAIL_INPUT)
        self.perform_element_click(LP.EMAIL_INPUT)
        self.input_text_into_field(LP.EMAIL_INPUT, email)

    @allure.step('Ввести пароль для авторизации')
    def enter_user_password(self, password):
        self.wait_for_element_visibility(LP.PASSWORD_INPUT)
        self.perform_element_click(LP.PASSWORD_INPUT)
        self.input_text_into_field(LP.PASSWORD_INPUT, password)

    @allure.step('Подтвердить вход в систему')
    def submit_login_form(self):
        self.wait_and_click_when_ready(LP.LOGIN_BUTTON)

    @allure.step('Перейти к форме восстановления пароля')
    def navigate_to_password_recovery(self):
        self.perform_element_click(LP.FORGOT_PASSWORD_LINK)
        