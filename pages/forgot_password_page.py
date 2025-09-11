import allure
from pages.base_page import BasePage
from data import format_locators
from urls import Urls
from locators.forgot_password_page_locators import ForgotPasswordPageLocators as FP

class ForgotPasswordPage(BasePage):

    @allure.step('Перейти к форме сброса пароля')
    def navigate_to_password_reset_page(self):
        self.navigate_to_url(Urls.FORGOT_PASSWORD)

    @allure.step('Ввести email для восстановления пароля')
    def enter_email_for_reset(self, email):
        self.perform_element_click(FP.EMAIL_INPUT_FIELD)
        self.input_text_into_field(FP.EMAIL_INPUT_FIELD, email)

    @allure.step('Ожидать появление поля нового пароля')
    def wait_for_new_password_field_visibility(self):
        self.wait_for_element_visibility(FP.NEW_PASSWORD_INPUT_FIELD)

    @allure.step('Найти поле ввода email на странице сброса')
    def locate_email_input_element(self):
        return self.locate_single_element(FP.EMAIL_INPUT_FIELD)
    @allure.step('Начать процесс восстановления пароля')
    def submit_password_reset_request(self):
        self.perform_element_click(FP.RESET_PASSWORD_BUTTON)

    @allure.step('Ожидать появление кнопки сохранения пароля')
    def wait_for_save_button_appearance(self):
        self.wait_for_element_visibility(FP.SAVE_PASSWORD_BUTTON)

    @allure.step('Активировать поле email на странице сброса')
    def activate_email_input_field(self):
        self.perform_element_click(FP.EMAIL_INPUT_FIELD)

    @allure.step('Установить новый пароль в форме')
    def enter_new_password(self, password):
        self.perform_element_click(FP.NEW_PASSWORD_INPUT_FIELD)
        self.input_text_into_field(FP.NEW_PASSWORD_INPUT_FIELD, password)

    @allure.step('Переключить видимость ввода пароля')
    def toggle_password_visibility(self):
        self.perform_element_click(FP.TOGGLE_PASSWORD_VISIBILITY_ICON)


    @allure.step('Проверить выделение поля нового пароля')
    def check_password_field_highlighting(self):
        input_element = self.locate_single_element(FP.NEW_PASSWORD_INPUT_FIELD)
        parent_div = input_element.find_element(*format_locators)

        classes = parent_div.get_attribute("class")
        print("PARENT DIV CLASSES:", classes)  # DEBUG

        return "input_status_active" in classes