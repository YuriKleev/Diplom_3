import allure

from page_objects.main_page import MainPage
from page_objects.order_feed_page import OrderFeedPage
from locators.main_page_locators import MainPageLocators

from urls import *

class TestMainFunctionality:

    @allure.title("Проверка перехода по клику на «Конструктор»")
    @allure.description("Проверяем, что при нажатии на кнопку «Конструктор» происходит переход на страницу с конструктором бургеров")
    def test_go_to_constructor_success(self, driver):
        main_page = MainPage(driver)
        order_feed_page = OrderFeedPage(driver)
        main_page.click_order_feed_button()
        order_feed_page.wait_load_order_feed_page()
        main_page.click_constructor_button()
        main_page.wait_load_main_page()
        current_url = main_page.get_current_url()

        assert current_url == MAIN_PAGE_URL


    @allure.title("Проверка перехода по клику на «Лента заказов»")
    @allure.description("Проверяем, что при нажатии на кнопку «Лента заказов» происходит переход на страницу с лентой заказов")
    def test_go_to_order_feed_success(self, driver):
        main_page = MainPage(driver)
        order_feed_page = OrderFeedPage(driver)
        main_page.overlay_is_invisible()
        main_page.click_order_feed_button()
        order_feed_page.wait_load_order_feed_page()
        current_url = main_page.get_current_url()

        assert current_url == ORDER_FEED_PAGE_URL


    @allure.title("Проверка открытия модального окна по клику на ингредиент")
    @allure.description("Проверяем, что при нажатии на ингредиент появляется всплывающее окно с деталями")
    def test_click_on_ingredient_opens_modal_window_success(self, driver):
        main_page = MainPage(driver)
        main_page.wait_load_main_page()
        main_page.select_ingredient()

        assert main_page.modal_window_is_visible()


    @allure.title("Проверка закрытия модального окна по клику на крестик")
    @allure.description("Проверяем, что при нажатии на кнопку закрытия модального окна (крестик) оно закрывается")
    def test_modal_window_closes_via_close_button_success(self, driver):
        main_page = MainPage(driver)
        main_page.wait_load_main_page()
        main_page.select_ingredient()
        main_page.close_ingredient_details_modal_window()

        assert main_page.modal_window_is_invisible()


    @allure.title("Проверка работы счетчика ингредиента")
    @allure.description("Проверяем, что при добавлении ингредиента в заказ счётчик этого ингредиента увеличивается")
    def test_ingredient_counter_increases_when_quantity_of_ingredient_increases_success(self, driver):
        main_page = MainPage(driver)
        main_page.wait_load_main_page()
        initial_quantity = main_page.get_ingredient_quantity()
        main_page.add_ingredient_to_constructor()
        new_quantity = main_page.get_ingredient_quantity()

        assert new_quantity > initial_quantity
