from selenium.webdriver.common.by import By

class MainPageLocators():

    LOGO_STELLARBURGERS=(By.XPATH, '//div/a[@href="/"]')     # Лого Stellar Burgers
    PROFILE_BUTTON=(By.XPATH, '//p[text()="Личный Кабинет"]')     # Кнопка перехода в личный кабинет
    CONSTRUCTOR_BUTTON = (By.XPATH, './/p[text()="Конструктор"]')     # Кнопка перехода в конструктор
    ORDER_FEED_BUTTON = (By.XPATH, './/p[text()="Лента Заказов"]')     # Кнопка перехода в ленту заказов
    FLUORESCENT_BUN = (By.XPATH, '(.//a[contains(@class,"BurgerIngredient_ingredient")])[1]')     # Первый ингредиент
    CLOSE_MODAL_BUTTON = (By.XPATH, './/button[contains(@class,"Modal_modal__close")]')     # Кнопка закрытия окна с деталями ингредиента (крестик)
    MODAL_WINDOW = (By.XPATH, './/h2[text()="Детали ингредиента"]')     # Модальное окно с деталями ингредиента
    
    
    MAKE_ORDER_BUTTON = (By.XPATH, './/button[text()="Оформить заказ"]')     # кнопка "Оформить заказ"
    ORDER_NUMBER = (By.XPATH, './/h2[contains(@class,"Modal_modal__title_shadow")]')     # Номер (идентификатор) заказа

    MODAL_CONTENT_BOX = (By.XPATH, './/div[contains(@class, "Modal_modal__contentBox")]')     # Модальное окно с номером заказа
    
    INGREDIENT_COUNTER = (By.XPATH, '(.//p[contains(@class, "counter_counter__num")])[1]')     # Счетчик количества первых булочек в бургере 
    BURGER_CONSTRUCTOR_BASKET = (By.XPATH, '//ul[contains(@class, "BurgerConstructor_basket__list")]')     # Список ингредиентов в бургере

    OVERLAY = (By.XPATH, ".//div[contains(@class, 'Modal_modal_overlay__x2ZCr')]/parent::div")     # Оверлей
