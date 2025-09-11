import allure
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import ElementClickInterceptedException

from locators.constructor_page_locators import ConstructorPageLocators as CPL
from locators.order_feed_page_locators import OrderFeedPageLocators as OFPL
from locators.profile_page_locators import ProfilePageLocators as PPL
from locators.login_page_locators import LoginPageLocators as LPL


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.browser_name = driver.capabilities.get("browserName", "").lower()
        self.wait = WebDriverWait(self.driver, 30)

    @allure.step('Нажать кнопку "Лента заказов" в хедере и дождаться загрузки страницы')
    def navigate_to_orders_feed_via_header(self):
        self.perform_element_click(CPL.ORDER_LIST_BUTTON)
        self.wait_for_element_visibility(OFPL.ORDERS_TOTAL_VALUE)

    @allure.step('Нажать кнопку "Конструктор" в хедере и дождаться загрузки страницы')
    def navigate_to_constructor_via_header(self):
        self.perform_element_click(CPL.CONSTRUCTOR_BUTTON)
        self.wait_for_element_visibility(CPL.CRATOR_BUN_N_200i)


    @allure.step('Нажать кнопку "Личный кабинет" в хедере и дождаться загрузки профиля')
    def navigate_to_profile_via_header(self):
        self.wait.until(EC.invisibility_of_element_located(CPL.MODAL_WINDOW_OVERLAY))
        self.perform_element_click(PPL.PERSONAL_ACCOUNT_BUTTON)
        self.wait_for_element_visibility(PPL.ORDER_HISTORY_BUTTON)

    @allure.step('Получение текущей страницы')
    def get_current_page_url(self):
        return self.driver.current_url

    @allure.step('Переход на страницу {url}')
    def navigate_to_url(self, url):
        self.driver.get(url)

    @allure.step('Проверка наличия элемента')
    def wait_for_element_presence(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    @allure.step('Ожидание видимости элемента')
    def wait_for_element_visibility(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def wait_for_page_load_completion(self, locator):
        self.wait.until(EC.visibility_of_element_located(locator))

    @allure.step('Клик по элементу в chrome')
    def perform_chrome_click(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    @allure.step('Клик по элементу в firefox')
    def perform_firefox_click(self, locator):
        target = self.check_element_is_clickable(locator)
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", target)
        ActionChains(self.driver).move_to_element(target).click().perform()

    @allure.step('Клик по кнопке "Лента заказов"')
    def click_orders_feed_navigation_button(self):
        self.wait_for_element_visibility(CPL.ORDER_LIST_BUTTON)
        self.perform_element_click(CPL.ORDER_LIST_BUTTON)

    @allure.step('Клик по элементу')
    def perform_element_click(self, locator):
        try:
            if self.browser_name == "chrome":
                self.perform_chrome_click(locator)
            elif self.browser_name == "firefox":
                self.perform_firefox_click(locator)
        except ElementClickInterceptedException:
            element = self.wait_for_element_visibility(locator)
            self.driver.execute_script("arguments[0].click();", element)

    @allure.step('Скролл до элемента')
    def scroll_element_into_view(self, locator):
        element = self.wait_for_element_presence(locator)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)

    @allure.step('Ожидание кликабельности элемента и клик по нему')
    def wait_and_click_when_ready(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    @allure.step('Ожидание кликабельности элемента')
    def wait_for_element_clickability(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator))

    @allure.step('Поиск элемента')
    def locate_single_element(self, locator):
        return self.driver.find_element(*locator)

    @allure.step('Поиск элементов')
    def locate_multiple_elements(self, locator):
        return self.driver.find_elements(*locator)


    @allure.step('Перетаскивание элемента в Chrome')
    def perform_chrome_drag_and_drop(self, source_locator, target_locator):
        source_element = self.locate_single_element(source_locator)
        target_element = self.locate_single_element(target_locator)

        actions = ActionChains(self.driver)
        actions.drag_and_drop(source_element, target_element).perform()


    @allure.step('Перетаскивание элемента  в Firefox')
    def perform_firefox_drag_and_drop(self, source_locator, target_locator):
        source = self.locate_single_element(source_locator)
        target = self.locate_single_element(target_locator)

        script = """
            function simulateDragDrop(sourceNode, destinationNode) {
                var dataTransfer = new DataTransfer();

                var dragStartEvent = new DragEvent('dragstart', {
                    bubbles: true,
                    cancelable: true,
                    dataTransfer: dataTransfer
                });
                sourceNode.dispatchEvent(dragStartEvent);

                var dragEnterEvent = new DragEvent('dragenter', {
                    bubbles: true,
                    cancelable: true,
                    dataTransfer: dataTransfer
                });
                destinationNode.dispatchEvent(dragEnterEvent);

                var dragOverEvent = new DragEvent('dragover', {
                    bubbles: true,
                    cancelable: true,
                    dataTransfer: dataTransfer
                });
                destinationNode.dispatchEvent(dragOverEvent);

                var dropEvent = new DragEvent('drop', {
                    bubbles: true,
                    cancelable: true,
                    dataTransfer: dataTransfer
                });
                destinationNode.dispatchEvent(dropEvent);

                var dragEndEvent = new DragEvent('dragend', {
                    bubbles: true,
                    cancelable: true,
                    dataTransfer: dataTransfer
                });
                sourceNode.dispatchEvent(dragEndEvent);
            }
            simulateDragDrop(arguments[0], arguments[1]);
        """
        self.driver.execute_script(script, source, target)


    @allure.step('Скролл до элемента  и клик по нему')
    def scroll_to_element_and_click(self, element):
        self.driver.execute_script("arguments[0].scrollIntoView();", element)
        element.click()

    @allure.step('Получение текста элемента')
    def extract_element_text_content(self, locator):
        self.wait.until(lambda driver: driver.find_element(*locator).text.strip() != "")
        return self.driver.find_element(*locator).text.strip()

    @allure.step('Заполнение поля ')
    def input_text_into_field(self, locator, text):
        self.driver.find_element(*locator).clear()
        self.driver.find_element(*locator).send_keys(text)

    @allure.step('Проверить кликабельность элемента')
    def verify_element_clickable_state(self, locator):
        return WebDriverWait(self.driver, 15).until(EC.element_to_be_clickable(locator))

    @allure.step('Проверить отображение элемента')
    def verify_element_display_status(self, locator):
        return self.driver.find_element(*locator).is_displayed()


    @allure.step('Проверка отображения модального окна')
    def check_modal_window_open_state(self, locator):
        return self.locate_single_element(locator).is_displayed()


    @allure.step('Проверка закрытия модального окна')
    def check_modal_window_closed_state(self, locator):
        return not self.locate_single_element(locator).is_displayed()

    @allure.step('Проверка отображения элемента')
    def verify_element_visibility_status(self, locator):
        try:
            return self.driver.find_element(*locator).is_displayed()
        except Exception:
            return False

    @allure.step('Ожидание, пока элемент исчезнет')
    def wait_for_element_disappearance(self, locator, timeout=7):
        try:
            WebDriverWait(self.driver, timeout).until_not(EC.visibility_of_element_located(locator))
            return True
        except Exception:
            return False


    @allure.step('Кликнуть по элементу через JavaScript')
    def perform_javascript_click(self, locator):
        element = self.wait_for_element_visibility(locator)
        self.driver.execute_script("arguments[0].click();", element)

    @allure.step('Ожидание видимости элемента')
    def wait_for_element_visibility_with_timeout(self, locator, timeout=10):
        wait = WebDriverWait(self.driver, timeout=timeout, poll_frequency=0.5)
        return wait.until(EC.visibility_of_element_located(locator))

    @allure.step('Ожидание, пока текст элемента станет корректным')
    def wait_for_valid_order_number_appearance(self, locator, timeout=60):
        wait = WebDriverWait(self.driver, timeout=timeout, poll_frequency=0.5)
        def check_order_number(driver):
            try:
                element = driver.find_element(*locator)
                text = element.text.strip()
                # More lenient validation - just check it's not empty and not the placeholder
                return len(text) > 0 and text != '9999' and text != ''
            except:
                return False
        wait.until(check_order_number)

    @allure.step('Получение текста элемента')
    def get_validated_element_text(self, locator):
        self.wait.until(lambda driver: driver.find_element(*locator).text.strip() != "")
        return self.driver.find_element(*locator).text.strip()

    @allure.step('Простой клик по элементу')
    def click_element(self, locator):
        self.perform_element_click(locator)

    @allure.step('Ожидание видимости элемента')
    def wait_for_visible_element(self, locator):
        return self.wait_for_element_visibility(locator)

    @allure.step('Ожидание видимости элемента')
    def wait_until_visible(self, locator):
        return self.wait_for_element_visibility(locator)

    @allure.step('Ожидание появления валидного номера заказа')
    def wait_for_non_placeholder_order_number(self, locator):
        self.wait_for_valid_order_number_appearance(locator)

    @allure.step('Проверка кликабельности элемента')
    def check_element_is_clickable(self, locator):
        return self.wait.until(EC.element_to_be_clickable(locator))
        