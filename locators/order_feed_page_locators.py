from selenium.webdriver.common.by import By

class OrderFeedPageLocators():

    TOTAL_ORDERS = (By.XPATH, './/p[text()="Выполнено за все время:"]/following-sibling::p')     # Счетчик заказов за все время
    TODAY_ORDERS = (By.XPATH, './/p[text()="Выполнено за сегодня:"]/following-sibling::p')     # Счетчик заказов за сегодня
    IN_PROGRESS_ORDERS = (By.XPATH, './/ul[contains(@class, "OrderFeed_orderListReady")]/li')     # Счетчик заказов в работе
    PROFILE_BUTTON=(By.XPATH, './/p[text()="Личный Кабинет"]')     # Кнопка перехода в личный кабинет
    OVERLAY = (By.XPATH, ".//div[contains(@class, 'Modal_modal_overlay__x2ZCr')]/parent::div")     # Оверлей
