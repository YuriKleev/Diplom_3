import allure

from page_objects.base_page import BasePage
from locators.auth_page_locators import RegAndLoginPageLocators

from helper import generate_registration_data

class AuthPage(BasePage):

    @allure.step('Ожидание загрузки страницы')
    def wait_load_page(self, page):
        self.wait_for_element_visibility(page)

    @allure.step('Заполнение поля Имя')
    def user_name(self, name):
        self.fill_field(RegAndLoginPageLocators.INPUT_NAME, name)

    @allure.step('Заполнение поля Email')
    def user_email(self, email, locator):
        self.fill_field(locator, email)

    @allure.step('Заполнение поля Пароль')
    def user_password(self, password, locator):
        self.fill_field(locator, password)

    @allure.step('Нажатие кнопки Зарегистрироваться')
    def click_reg_button(self, locator):
        self.click_element(locator)

    @allure.step('Нажатие кнопки Войти')
    def click_login_button(self):
        self.click_element(RegAndLoginPageLocators.LOGIN_BUTTON)


    @allure.step('Регистрация и авторизация пользователя')
    def register_and_login_user_flow(self):
        self.wait_load_page(RegAndLoginPageLocators.REG_BUTTON_ON_LOGIN_PAGE)
        self.click_reg_button(RegAndLoginPageLocators.REG_BUTTON_ON_LOGIN_PAGE)
        name, email, password = generate_registration_data(8)
        self.user_name(name)
        self.user_email(email, RegAndLoginPageLocators.INPUT_EMAIL)
        self.user_password(password, RegAndLoginPageLocators.INPUT_PASSWORD)
        self.click_reg_button(RegAndLoginPageLocators.REG_BUTTON_ON_REG_PAGE)
        self.wait_load_page(RegAndLoginPageLocators.LOGIN_BUTTON)
        self.user_email(email, RegAndLoginPageLocators.LOGIN_EMAIL_INPUT)
        self.user_password(password, RegAndLoginPageLocators.LOGIN_PASSWORD_INPUT)
        self.click_login_button()
