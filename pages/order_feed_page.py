import allure
from pages.base_page import BasePage
from urls import Urls
from locators.order_feed_page_locators import OrderFeedPageLocators as OFPL


class OrderFeedPage(BasePage):
    @allure.step('Перейти на страницу ленты всех заказов')
    def navigate_to_orders_feed_page(self):
        self.navigate_to_url(Urls.FEED_OF_ORDERS)

    @allure.step('Открыть детали первого заказа из списка')
    def open_first_order_details_modal(self):
        self.verify_element_clickable_state(OFPL.FIRST_ORDER_HISTORY_ITEM)
        self.perform_element_click(OFPL.FIRST_ORDER_HISTORY_ITEM)
        self.wait_for_element_visibility(OFPL.ORDER_MODAL)
        self.wait_for_element_visibility(OFPL.ORDER_MODAL_CONTENT_TITLE)

    @allure.step('Ожидать завершение загрузки всех элементов')
    def wait_for_orders_feed_complete_load(self):
        self.wait_for_page_load_completion(OFPL.ORDERS_TOTAL_LABEL)
        self.wait_for_element_visibility(OFPL.FIRST_ORDER_HISTORY_ITEM)

    @allure.step('Переход к ленте заказов через навигацию')
    def navigate_to_orders_feed_via_menu(self):
        self.wait_for_element_visibility(OFPL.ORDER_LIST_BUTTON)
        self.perform_element_click(OFPL.ORDER_LIST_BUTTON)
        self.wait_for_element_visibility(OFPL.ORDERS_TOTAL_VALUE)

    @allure.step('Получить заголовок модального окна')
    def get_modal_window_title(self):
        return self.extract_element_text_content(OFPL.ORDER_MODAL_CONTENT_TITLE)

    @allure.step('Собрать список номеров выполненных заказов')
    def collect_completed_order_numbers(self):
        order_elements = self.locate_multiple_elements(OFPL.ORDERS_READY_NUMBERS)
        return [elem.text.strip() for elem in order_elements if elem.text.strip()]

    @allure.step('Проверить открытие окна деталей заказа')
    def check_order_details_modal_visibility(self):
        return self.verify_element_visibility_status(OFPL.ORDER_MODAL)

    @allure.step('Извлечь все номера заказов с текущей страницы')
    def extract_all_order_numbers_from_feed(self):
        self.wait_for_element_visibility(OFPL.ORDER_NUMBERS_IN_FEED)
        order_elements = self.locate_multiple_elements(OFPL.ORDER_NUMBERS_IN_FEED)
        order_numbers = []

        for elem in order_elements:
            full_text = elem.text.strip()
            if full_text.startswith('#'):
                number = full_text[1:8]  # обрезаем # и берём 7 цифр
                order_numbers.append(number)

        return order_numbers

    @allure.step('Получить общий счетчик выполненных заказов')
    def get_total_orders_counter_value(self):
        self.wait_for_element_visibility(OFPL.ORDERS_TOTAL_VALUE)
        total_text = self.driver.find_element(*OFPL.ORDERS_TOTAL_VALUE).text
        return int(total_text.replace(' ', ''))

    @allure.step('Получить счетчик выполненных заказов за сегодня')
    def get_today_orders_counter_value(self):
        self.wait_for_visible_element(OFPL.ORDERS_TODAY_VALUE)
        total_text = self.driver.find_element(*OFPL.ORDERS_TODAY_VALUE).text
        return int(total_text.replace(' ', ''))

    @allure.step('Получить номера заказов из списка выполняемых')
    def get_in_progress_order_numbers(self):
        self.wait_for_visible_element(OFPL.ORDERS_IN_PROGRESS_LIST)
        elements = self.locate_multiple_elements(OFPL.ORDERS_IN_PROGRESS_LIST)
        return [el.text.strip() for el in elements]

    @allure.step('Ожидать отображение счётчика сегодняшних заказов')
    def wait_for_today_counter_visibility(self):
        self.wait_for_visible_element(OFPL.ORDERS_TODAY_VALUE)

    @allure.step('Отследить увеличение общего счётчика заказов')
    def monitor_total_counter_increment(self, baseline_value, timeout=30):
        from selenium.webdriver.support.wait import WebDriverWait
        wait = WebDriverWait(self.driver, timeout)
        wait.until(lambda driver: self.get_total_orders_counter_value() > baseline_value)

    @allure.step('Отследить изменение счётчика сегодняшних заказов')
    def monitor_today_counter_increment(self, baseline_value, timeout=30):
        from selenium.webdriver.support.wait import WebDriverWait
        wait = WebDriverWait(self.driver, timeout)
        wait.until(lambda driver: self.get_today_orders_counter_value() > baseline_value)