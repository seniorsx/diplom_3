import allure
from pages.base_page import BasePage
from urls import Urls
from locators.profile_page_locators import ProfilePageLocators as PP


class ProfilePage(BasePage):
    @allure.step('Перейти на страницу личного кабинета')
    def navigate_to_user_profile_page(self):
        self.navigate_to_url(Urls.PERSONAL_ACCOUNT)

    @allure.step('Перейти в профиль через кнопку в хедере')
    def navigate_to_profile_via_header(self):
        super().navigate_to_profile_via_header()

    @allure.step('Открыть страницу истории всех заказов')
    def navigate_to_order_history_page(self):
        self.navigate_to_url(Urls.ORDERS_HISTORY)

    @allure.step('Перейти к списку заказов через навигацию')
    def access_order_history_section(self):
        self.wait_for_page_load_completion(PP.ORDER_HISTORY_BUTTON)
        self.perform_element_click(PP.ORDER_HISTORY_BUTTON)



    @allure.step('Ожидать полную загрузку страницы профиля')
    def wait_for_profile_page_complete_load(self):
        self.wait_for_element_visibility(PP.LOGOUT_BUTTON)

    @allure.step('Ожидать отображение списка заказов')
    def wait_for_order_history_page_load(self):
        self.wait_for_element_visibility(PP.ORDER_LIST_ITEMS)



    @allure.step('Навигация из профиля к ленте заказов')
    def navigate_from_profile_to_orders_feed_simple(self):
        self.wait_for_page_load_completion(PP.ORDER_HISTORY_BUTTON)
        self.perform_element_click(PP.ORDER_HISTORY_BUTTON)




    @allure.step('Выполнить выход из учётной записи')
    def perform_user_logout(self):
        self.perform_element_click(PP.LOGOUT_BUTTON)

    @allure.step('Переход к общей ленте заказов через меню')
    def navigate_from_profile_to_orders_feed(self):
        self.wait_for_page_load_completion(PP.PROFILE_BUTTON)
        self.perform_element_click(PP.PROFILE_BUTTON)
        self.perform_element_click(PP.ORDER_HISTORY_BUTTON)
        self.wait_for_page_load_completion(PP.ORDER_LIST_ITEMS)

    @allure.step('Извлечь все элементы заказов из профиля')
    def get_all_profile_order_elements(self):
        return self.locate_multiple_elements(PP.ORDER_LIST_ITEMS)

    @allure.step('Найти номер последнего заказа в истории')
    def extract_most_recent_order_number(self):
        order_items = self.get_all_profile_order_elements()
        if not order_items:
            raise AssertionError("История заказов пуста")
        most_recent_order = order_items[0]
        order_number_element = most_recent_order.find_element(*PP.ORDER_NUMBER_IN_ITEM)
        return order_number_element.text.strip()

    