import allure

from page_objects.base_page import BasePage
from locators.order_feed_page_locators import OrderFeedPageLocators
from locators.auth_page_locators import RegAndLoginPageLocators


class OrderFeedPage(BasePage):

    @allure.step('Ожидание загрузки страницы ленты заказов')
    def wait_load_order_feed_page(self):
        self.wait_for_element_visibility(OrderFeedPageLocators.TODAY_ORDERS)

    @allure.step("Получение количества заказов, выполненных за всё время")
    def get_total_orders_quantity(self):
        quantity = self.get_element_text(OrderFeedPageLocators.TOTAL_ORDERS)
        return int(quantity)

    @allure.step("Получение количества заказов, выполненных за сегодня")
    def get_today_orders_quantity(self):
        return self.get_element_text(OrderFeedPageLocators.TODAY_ORDERS)

    @allure.step("Ожидание появления номера заказа в разделе «В работе»")
    def show_order_number(self):       
        self.change_element_text(OrderFeedPageLocators.IN_PROGRESS_ORDERS, 'Все текущие заказы готовы!')

    @allure.step("Получение номера заказа в разделе «В работе»")
    def get_in_progress_order_number(self):
        return self.get_element_text(OrderFeedPageLocators.IN_PROGRESS_ORDERS)

    @allure.step("Ожидание исчезновения оверлея")
    def overlay_is_invisible(self):
        return self.wait_for_element_invisibility(OrderFeedPageLocators.OVERLAY)

    @allure.step('Выход из личного кабинета')
    def logout_user(self):
        self.wait_element_to_be_clickable(OrderFeedPageLocators.PROFILE_BUTTON)
        self.click_element(OrderFeedPageLocators.PROFILE_BUTTON)
        self.overlay_is_invisible()
        self.wait_element_to_be_clickable(RegAndLoginPageLocators.LOGOUT_BUTTON)
        self.click_element(RegAndLoginPageLocators.LOGOUT_BUTTON)
