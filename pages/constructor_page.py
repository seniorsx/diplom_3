import allure
from pages.base_page import BasePage
from urls import Urls
from locators.constructor_page_locators import ConstructorPageLocators as CPL


class ConstructorPage(BasePage):

    @allure.step('Открыть главную страницу конструктора бургеров')
    def navigate_to_burger_constructor(self):
        self.navigate_to_url(Urls.MAIN_PAGE)

    @allure.step('Создать заказ бургера через конструктор')
    def build_and_submit_burger_order(self):
        self.wait_for_element_visibility(CPL.CRATOR_BUN_N_200i)
        self.add_bun_to_burger_basket()
        self.wait_for_element_visibility(CPL.BURGER_BASKET)
        self.submit_burger_order()

    @allure.step('Ожидать полную загрузку страницы конструктора')
    def wait_for_constructor_page_load(self):
        self.wait_for_page_load_completion(CPL.CREATE_ORDER_BUTTON)


    @allure.step('Перейти к форме входа через кнопку авторизации')
    def access_login_from_main_page(self):
        self.wait_for_element_visibility(CPL.LOGIN_BUTTON)
        self.perform_element_click(CPL.LOGIN_BUTTON)


    @allure.step('Перейти в раздел конструктора через навигацию')
    def navigate_to_constructor_section(self):
        self.perform_element_click(CPL.CONSTRUCTOR_BUTTON)

    @allure.step('Оформить заказ через кнопку создания')
    def submit_burger_order(self):
        self.perform_element_click(CPL.CREATE_ORDER_BUTTON)

    @allure.step('Открыть детали ингредиента кликом по булочке')
    def open_bun_ingredient_details(self):
        self.perform_element_click(CPL.CRATOR_BUN_N_200i)
        self.wait_for_visible_element(CPL.INGRIDIENT_MODAL_WINDOW)

    @allure.step('Добавить булочку в корзину перетаскиванием')
    def add_bun_to_burger_basket(self):
        if self.browser_name == "chrome":
            self.perform_chrome_drag_and_drop(CPL.CRATOR_BUN_N_200i, CPL.BASKET_CONTAINER)
        elif self.browser_name == 'firefox':
            self.perform_firefox_drag_and_drop(CPL.CRATOR_BUN_N_200i, CPL.BASKET_CONTAINER)

    @allure.step('Получить номер готового заказа с форматированием')
    def retrieve_formatted_order_number(self):
        self.wait_until_visible(CPL.MODAL_ORDER_NUMBER)
        self.wait_for_non_placeholder_order_number(CPL.MODAL_ORDER_NUMBER)
        order_number = self.get_validated_element_text(CPL.MODAL_ORDER_NUMBER)
        return f'0{order_number}'

    @allure.step('Проверить отображение модального окна ингредиента')
    def check_ingredient_modal_visibility(self):
        return self.verify_element_visibility_status(CPL.INGRIDIENT_MODAL_WINDOW)

    @allure.step('Ожидать появление окна с деталями ингредиента')
    def wait_for_ingredient_modal_appearance(self):
        self.wait_for_visible_element(CPL.INGRIDIENT_MODAL_WINDOW)

    @allure.step('Убедиться что окно ингредиента закрылось')
    def verify_ingredient_modal_closure(self):
        return self.wait_for_element_disappearance(CPL.INGRIDIENT_MODAL_WINDOW)

    @allure.step('Ожидать появление валидного номера заказа')
    def wait_for_valid_order_number_display(self):
        self.wait_until_visible(CPL.MODAL_ORDER_NUMBER)
        self.wait_for_non_placeholder_order_number(CPL.MODAL_ORDER_NUMBER)

    @allure.step('Получить значение счетчика выбранного ингредиента')
    def get_ingredient_counter_value(self):
        text = self.extract_element_text_content(CPL.COUNTER_CRATOR_BUN_N_200i)
        return int(text) if text.isdigit() else 0

    @allure.step('Закрыть активное модальное окно')
    def close_active_modal_dialog(self):
        self.perform_element_click(CPL.MODAL_WINDOW_CLOSE_BUTTON)

    @allure.step('Завершить оформление и перейти к ленте заказов')
    def complete_order_and_navigate_to_feed(self):
        self.close_active_modal_dialog()
        self.click_element(CPL.ORDER_LIST_BUTTON)

    @allure.step('Завершить оформление и перейти в личный кабинет')
    def complete_order_and_navigate_to_profile(self):
        self.close_active_modal_dialog()
        self.perform_element_click(CPL.PERSONAL_ACCOUNT_BUTTON)

    @allure.step('Перейти к просмотру ленты заказов')
    def navigate_to_orders_feed(self):
        self.click_element(CPL.ORDER_LIST_BUTTON)

    @allure.step('Перейти в раздел профиля пользователя')
    def navigate_to_user_profile(self):
        self.perform_element_click(CPL.PERSONAL_ACCOUNT_BUTTON)