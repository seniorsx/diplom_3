import allure
from pages.forgot_password_page import ForgotPasswordPage as FP
from pages.login_page import LoginPage as LP
from urls import Urls
from helpers import GeneratorData as GD

class TestForgotPassword:

    @allure.title('Переод на станницу ввода почты для востановления пароля после нажатия на кнопку "Восстановить пароль"')
    def test_forgot_password_link_redirects_to_restore_page(self, driver):
        login = LP(driver)
        login.navigate_to_login_page()
        login.navigate_to_password_recovery()
        current_url = login.get_current_page_url()
        assert current_url == Urls.FORGOT_PASSWORD

    @allure.title('Переход на старницу востановления парола после вводы почты')
    def test_forgot_password_allows_email_input_and_submission(self,driver):
        fp = FP(driver)

        fp.navigate_to_password_reset_page()
        fp.locate_email_input_element()
        fp.activate_email_input_field()
        fp.enter_email_for_reset(GD.generate_email())
        fp.submit_password_reset_request()
        fp.wait_for_save_button_appearance()

        assert fp.get_current_page_url() == Urls.RESET_PASSWORD

    @allure.title('Поле ввода пароля подсвечивается после нажатия на кнопку "Показать/скрыть пароль"')
    def test_password_field_highlights_on_toggle_visibility(self,driver):
        fp = FP(driver)
        fp.navigate_to_password_reset_page()
        fp.activate_email_input_field()
        fp.enter_email_for_reset(GD.generate_email())
        fp.submit_password_reset_request()
        fp.wait_for_new_password_field_visibility()
        fp.enter_new_password(GD.generate_password())
        fp.toggle_password_visibility()

        assert fp.check_password_field_highlighting()