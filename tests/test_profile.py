import allure
from pages.login_page import LoginPage as LP
from pages.profile_page import ProfilePage as PP
from urls import Urls


class TestProfile:

    @allure.title('Переход на страницу профиля для залогиненного пользователя')
    def test_should_navigate_to_profile_page_from_main_page(self, driver, register_user):
        login_page = LP(driver)
        profile_page = PP(driver)
        login_page.perform_user_authentication(register_user)
        profile_page.navigate_to_profile_via_header()
        profile_page.wait_for_profile_page_complete_load()
        current_url = profile_page.get_current_page_url()

        assert current_url == Urls.PERSONAL_ACCOUNT, f'Current url: {current_url}'

    @allure.title('Переход на страницу истории заказов')
    def test_should_open_order_history_from_profile_page(self, driver, register_user):
        login_page = LP(driver)
        profile_page = PP(driver)
        login_page.perform_user_authentication(register_user)
        profile_page.navigate_to_profile_via_header()
        profile_page.wait_for_profile_page_complete_load()
        profile_page.navigate_to_order_history_page()

        current_url = profile_page.get_current_page_url()
        assert current_url == Urls.ORDERS_HISTORY

    @allure.title('Выход из профиля')
    def test_should_logout_user_from_profile(self, driver, register_user):
        login_page = LP(driver)
        profile_page = PP(driver)
        login_page.perform_user_authentication(register_user)
        profile_page.navigate_to_profile_via_header()
        profile_page.wait_for_profile_page_complete_load()
        profile_page.perform_user_logout()
        login_page.wait_for_login_page_load()

        current_url = login_page.get_current_page_url()
        assert current_url == Urls.LOGIN_PAGE


       