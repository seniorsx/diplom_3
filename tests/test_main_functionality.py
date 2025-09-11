import allure
from pages.login_page import LoginPage as LP
from pages.constructor_page import ConstructorPage as CP
from urls import Urls



class TestBasicFunctionality:

    @allure.title('Переход на конструктор после нажатия на кнопку "Конструктор"')
    def test_navigate_to_constructor_via_header_button(self, driver):
        login_page = LP(driver)
        login_page.navigate_to_login_page()
        login_page.navigate_to_constructor_via_header()
        assert login_page.get_current_page_url() == Urls.MAIN_PAGE

    @allure.title('Переход на ленту заказов после нажатия на кнопку "Лента заказов"')
    def test_navigate_to_orders_feed_via_header_button(self, driver):
        constructor_page = CP(driver)
        constructor_page.navigate_to_burger_constructor()
        constructor_page.navigate_to_orders_feed_via_header()
        assert constructor_page.get_current_page_url() == Urls.FEED_OF_ORDERS

    @allure.title('Открытие модального окна ингредиента после нажатия на ингредиент')
    def test_open_ingredient_details_modal_on_click(self, driver):
        constructor_page = CP(driver)
        constructor_page.navigate_to_burger_constructor()
        constructor_page.open_bun_ingredient_details()
        assert constructor_page.check_ingredient_modal_visibility()

    @allure.title('Закрытие модального окна ингредиента после нажатия на крестик')
    def test_close_ingredient_modal_via_close_button(self, driver):
        constructor_page = CP(driver)

        constructor_page.navigate_to_burger_constructor()
        constructor_page.open_bun_ingredient_details()
        constructor_page.wait_for_ingredient_modal_appearance()
        constructor_page.close_active_modal_dialog()
        assert constructor_page.verify_ingredient_modal_closure()



    @allure.title('Добавление ингредиента в корзину')
    def test_ingredient_counter_increases_when_added_to_basket(self, driver):
        constructor_page = CP(driver)
        constructor_page.navigate_to_burger_constructor()
        counter_before = constructor_page.get_ingredient_counter_value()
        constructor_page.add_bun_to_burger_basket()
        counter_after = constructor_page.get_ingredient_counter_value()
        assert counter_after > counter_before


    @allure.title('Создание заказа авторизованным пользователем')
    def test_authenticated_user_can_create_burger_order(self, driver, register_user):
        login_page = LP(driver)
        login_page.perform_user_authentication(register_user)

        constructor_page = CP(driver)
        constructor_page.build_and_submit_burger_order()

        assert constructor_page.retrieve_formatted_order_number() != '09999'