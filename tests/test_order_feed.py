import allure

from page_objects.main_page import MainPage
from page_objects.order_feed_page import OrderFeedPage
from page_objects.auth_page import AuthPage


class TestOrderFeed:

    @allure.title("Проверка работы счетчика «Выполнено за всё время»")
    @allure.description("Проверяем, что при создании нового заказа счётчик «Выполнено за всё время» увеличивается")
    def test_total_orders_counter_increases_when_new_order_made_success(self, driver):
        main_page = MainPage(driver)
        auth_page = AuthPage(driver)
        order_feed_page = OrderFeedPage(driver)
        main_page.click_profile_button()
        auth_page.register_and_login_user_flow()
        main_page.wait_load_main_page()
        main_page.click_order_feed_button()
        order_feed_page.wait_load_order_feed_page()
        initial_total_quantity = order_feed_page.get_total_orders_quantity()
        main_page.click_constructor_button()
        main_page.make_order_flow()
        main_page.click_order_feed_button()
        order_feed_page.wait_load_order_feed_page()
        new_total_quantity = order_feed_page.get_total_orders_quantity()

        assert new_total_quantity > initial_total_quantity

        order_feed_page.logout_user()


    @allure.title("Проверка работы счетчика «Выполнено за сегодня»")
    @allure.description("Проверяем, что при создании нового заказа счётчик «Выполнено за сегодня» увеличивается")
    def test_today_orders_counter_increases_when_new_order_made_success(self, driver):
        main_page = MainPage(driver)
        auth_page = AuthPage(driver)
        order_feed_page = OrderFeedPage(driver)
        main_page.click_profile_button()
        auth_page.register_and_login_user_flow()
        main_page.click_order_feed_button()
        order_feed_page.wait_load_order_feed_page()
        initial_today_quantity = order_feed_page.get_today_orders_quantity()
        main_page.click_constructor_button()
        main_page.make_order_flow()
        main_page.click_order_feed_button()
        order_feed_page.wait_load_order_feed_page()
        new_today_quantity = order_feed_page.get_today_orders_quantity()

        assert new_today_quantity > initial_today_quantity

        order_feed_page.logout_user()


    @allure.title("Проверка наличия номера заказа в разделе «В работе»")
    @allure.description("Проверяем, что после оформления заказа его номер появляется в разделе «В работе»")
    def test_order_number_is_in_the_in_progress_section(self, driver):
        main_page = MainPage(driver)
        auth_page = AuthPage(driver)
        order_feed_page = OrderFeedPage(driver)
        main_page.click_profile_button()
        auth_page.register_and_login_user_flow()
        main_page.click_constructor_button()
        order_number = main_page.make_order_flow()
        order_number = f'0{order_number}'
        main_page.click_order_feed_button()
        order_feed_page.wait_load_order_feed_page()
        order_feed_page.show_order_number()
        in_progress_order = order_feed_page.get_in_progress_order_number()

        assert order_number == in_progress_order

        order_feed_page.logout_user()
