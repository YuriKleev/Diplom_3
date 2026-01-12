import allure

from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from seletools.actions import drag_and_drop

from conftest import driver

class BasePage:

    def __init__(self, driver):
        self.driver = driver

    @allure.step('Клик по элементу')
    def click_element(self, locator):
        self.driver.find_element(*locator).click()

    @allure.step('Поиск элемента')
    def find_element(self, locator):
        return self.driver.find_element(*locator)

    @allure.step('Ожидание видимости элемента')
    def wait_for_element_visibility(self, locator):
        return WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(locator))

    @allure.step("Ожидание исчезновения элемента")
    def wait_for_element_invisibility(self, locator):
        return WebDriverWait(self.driver, 10).until(EC.invisibility_of_element_located(locator))

    @allure.step('Ожидание кликабельности элемента')
    def wait_element_to_be_clickable(self, locator):
        WebDriverWait(self.driver, 7).until(EC.element_to_be_clickable(locator))

    @allure.step('Заполнение поля')
    def fill_field(self, locator, data):
        self.find_element(locator).clear()
        self.find_element(locator).send_keys(data)

    @allure.step("Получение текста элемента")
    def get_element_text(self, locator):
        return self.wait_for_element_visibility(locator).text

    @allure.step('Скролл до элемента')
    def scroll_to_element(self, locator):
        element = self.find_element(locator)
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)

    @allure.step('Получение адреса текущей страницы')
    def get_current_url(self):
        return self.driver.current_url

    @allure.step("Переместить элемент (ингредиент в корзину)")
    def drag_and_drop_element(self, source, target):
        drag_and_drop(self.driver, source, target)

    @allure.step("Ожидание изменения текста элемента")
    def change_element_text(self, locator, value):       
        WebDriverWait(self.driver, 20).until(lambda driver: self.get_element_text(locator) != value)
