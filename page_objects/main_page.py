import allure

from page_objects.base_page import BasePage
from locators.main_page_locators import MainPageLocators

class MainPage(BasePage):

    @allure.step('Ожидание загрузки главной страницы')
    def wait_load_main_page(self):
        self.wait_for_element_visibility(MainPageLocators.LOGO_STELLARBURGERS)

    @allure.step("Нажатие на кнопку конструктора")
    def click_constructor_button(self):
        self.overlay_is_invisible()
        self.wait_element_to_be_clickable(MainPageLocators.CONSTRUCTOR_BUTTON)
        self.click_element(MainPageLocators.CONSTRUCTOR_BUTTON)

    @allure.step("Нажатие на кнопку ленты заказов")
    def click_order_feed_button(self):
        self.overlay_is_invisible()
        self.wait_element_to_be_clickable(MainPageLocators.ORDER_FEED_BUTTON)
        self.click_element(MainPageLocators.ORDER_FEED_BUTTON)

    @allure.step("Нажатие на кнопку перехода в личный кабинет")
    def click_profile_button(self):
        self.overlay_is_invisible()
        self.wait_element_to_be_clickable(MainPageLocators.PROFILE_BUTTON)
        self.click_element(MainPageLocators.PROFILE_BUTTON)

    @allure.step("Нажатие на ингредиент для открытия модального окна с деталями ингредиента")
    def select_ingredient(self):
        self.scroll_to_element(MainPageLocators.FLUORESCENT_BUN)
        self.wait_element_to_be_clickable(MainPageLocators.FLUORESCENT_BUN)
        self.click_element(MainPageLocators.FLUORESCENT_BUN)

    @allure.step("Нажатие на кнопку закрытия модального окна с деталями ингредиента")
    def close_ingredient_details_modal_window(self):
        self.wait_element_to_be_clickable(MainPageLocators.CLOSE_MODAL_BUTTON)
        self.click_element(MainPageLocators.CLOSE_MODAL_BUTTON)

    @allure.step("Ожидание видимости модального окна с деталями ингредиента")
    def modal_window_is_visible(self):
        return self.wait_for_element_visibility(MainPageLocators.MODAL_WINDOW)

    @allure.step("Ожидание исчезновения модального окна с деталями ингредиента")
    def modal_window_is_invisible(self):
        return self.wait_for_element_invisibility(MainPageLocators.MODAL_WINDOW)

    @allure.step("Ожидание исчезновения оверлея")
    def overlay_is_invisible(self):
        return self.wait_for_element_invisibility(MainPageLocators.OVERLAY)

    @allure.step("Получение значения счётчика ингредиента")
    def get_ingredient_quantity(self):
        quantity = self.get_element_text(MainPageLocators.INGREDIENT_COUNTER)
        return int(quantity)

    @allure.step("Добавление (перетаскивание) ингредиента в корзину")
    def add_ingredient_to_constructor(self):
        source = self.find_element(MainPageLocators.FLUORESCENT_BUN)
        target = self.find_element(MainPageLocators.BURGER_CONSTRUCTOR_BASKET)
        self.drag_and_drop_element(source, target)

    @allure.step("Нажатие на кнопку Оформить заказ")
    def make_order(self):
        self.wait_element_to_be_clickable(MainPageLocators.MAKE_ORDER_BUTTON)
        self.click_element(MainPageLocators.MAKE_ORDER_BUTTON)

    @allure.step("Нажатие на кнопку закрытия модального окна с номером заказа")
    def close_modal_contentbox(self):
        self.wait_element_to_be_clickable(MainPageLocators.CLOSE_MODAL_BUTTON)
        self.click_element(MainPageLocators.CLOSE_MODAL_BUTTON)

    @allure.step("Ожидание видимости модального окна с номером заказа")
    def modal_contentbox_is_visible(self):
        return self.wait_for_element_visibility(MainPageLocators.MODAL_CONTENT_BOX)

    @allure.step("Ожидание исчезновения модального окна с номером заказа")
    def modal_contentbox_is_invisible(self):
        return self.wait_for_element_invisibility(MainPageLocators.MODAL_CONTENT_BOX)

    @allure.step("Ожидание появления номера заказа")
    def show_order_number(self):       
        self.change_element_text(MainPageLocators.ORDER_NUMBER, '9999')

    @allure.step("Получение номер заказа")
    def get_order_number(self):
        number = self.get_element_text(MainPageLocators.ORDER_NUMBER)
        return int(number)


    @allure.step('Оформление заказа')
    def make_order_flow(self):
        self.wait_load_main_page()
        self.add_ingredient_to_constructor()
        self.make_order()
        self.modal_contentbox_is_visible()
        self.show_order_number()
        order_number = self.get_order_number()
        self.close_modal_contentbox()
        self.modal_contentbox_is_invisible()
        return order_number
