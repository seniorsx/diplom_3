import allure
from pages.constructor_page import ConstructorPage as CP
from pages.login_page import LoginPage as LP
from pages.order_feed_page import OrderFeedPage as OF
from pages.profile_page import ProfilePage as PP


class TestOrderFeedFunctionality:

    @allure.title('Если кликнуть на заказ, откроется всплывающее окно с деталями')
    def test_order_details_popup_opens_on_click(self, driver, register_user):
        login_page = LP(driver)
        login_page.perform_user_authentication(register_user)

        orders = OF(driver)
        orders.navigate_to_orders_feed_page()
        orders.wait_for_orders_feed_complete_load()
        orders.open_first_order_details_modal()

        assert orders.check_order_details_modal_visibility(), 'Модальное окно заказа не открылось'


    @allure.title('Заказы пользователя отображаются в ленте заказов')
    def test_user_orders_displayed_in_order_feed(self, driver, register_user):
        login_page = LP(driver)
        login_page.perform_user_authentication(register_user)

        constructor_page = CP(driver)
        constructor_page.build_and_submit_burger_order()
        order_number = constructor_page.retrieve_formatted_order_number()
        constructor_page.complete_order_and_navigate_to_profile()

        profile = PP(driver)
        profile.access_order_history_section()
        profile.navigate_from_profile_to_orders_feed()

        feed = OF(driver)
        assert order_number in feed.extract_all_order_numbers_from_feed()


    @allure.title('Общее количество выполненных заказов увеличивается при создании нового заказа')
    def test_total_completed_orders_counter_increments_on_new_order(self, driver, register_user):

        login_page = LP(driver)
        login_page.perform_user_authentication(register_user)
        constructor_page = CP(driver)
        constructor_page.navigate_to_orders_feed()

        feed = OF(driver)
        feed.navigate_to_orders_feed_via_menu()
        before = feed.get_total_orders_counter_value()

        constructor_page = CP(driver)
        constructor_page.navigate_to_burger_constructor()
        constructor_page.build_and_submit_burger_order()
        constructor_page.complete_order_and_navigate_to_feed()

        feed.navigate_to_orders_feed_via_menu()
        feed.monitor_total_counter_increment(before)
        after = feed.get_total_orders_counter_value()
        assert before < after, f'Было: {before}, Стало: {after}'


    @allure.title('Количество выполненных заказов за сегодня увеличивается при создании нового заказа')
    def test_today_completed_orders_counter_increments_on_new_order(self, driver, register_user):
        login_page = LP(driver)
        login_page.perform_user_authentication(register_user)

        feed = OF(driver)
        feed.navigate_to_orders_feed_page()
        feed.wait_for_orders_feed_complete_load()
        feed.wait_for_today_counter_visibility()
        before = feed.get_today_orders_counter_value()

        constructor_page = CP(driver)
        constructor_page.navigate_to_burger_constructor()
        constructor_page.build_and_submit_burger_order()
        constructor_page.close_active_modal_dialog()
        feed = OF(driver)

        feed.navigate_to_orders_feed_via_menu()
        feed.monitor_today_counter_increment(before)
        after = feed.get_today_orders_counter_value()
        assert before < after, f'Было: {before}, Стало: {after}'


    @allure.title('Номер заказа появляется в разделе "В работе"')
    def test_new_order_number_appears_in_in_progress_section(self, driver, register_user):
        login_page = LP(driver)
        login_page.perform_user_authentication(register_user)

        constructor_page = CP(driver)
        constructor_page.build_and_submit_burger_order()
        order_number = constructor_page.retrieve_formatted_order_number()
        constructor_page.complete_order_and_navigate_to_feed()
        feed = OF(driver)

        assert order_number in feed.get_in_progress_order_numbers()