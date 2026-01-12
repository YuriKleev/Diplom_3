from selenium.webdriver.common.by import By

class RegAndLoginPageLocators():

    REG_BUTTON_ON_LOGIN_PAGE=(By.XPATH, '//a[text()="Зарегистрироваться"]')     # Кнопка "Зарегистрироваться" на странице входа
    INPUT_NAME=(By.XPATH, '//label[text()="Имя"]/following-sibling::input')     # Поле ввода имени на странице регистрации
    INPUT_EMAIL=(By.XPATH, '//label[text()="Email"]/following-sibling::input')     # Поле ввода Email на странице регистрации и на странице входа
    INPUT_PASSWORD=(By.NAME, 'Пароль')     # Поле ввода пароля на странице регистрации и на странице входа
    REG_BUTTON_ON_REG_PAGE=(By.XPATH, '//button[text()="Зарегистрироваться"]')     # Кнопка "Зарегистрироваться" на странице регистрации

    LOGIN_EMAIL_INPUT=(By.XPATH, "//input[@type='text']")     # Поле ввода логина на странице входа
    LOGIN_PASSWORD_INPUT=(By.XPATH, ".//input[@type='password']")     # Поле ввода пароля на странице входа
    LOGIN_BUTTON=(By.XPATH, '//button[text()="Войти"]')     # Кнопка "Войти" на странице входа
    LOGOUT_BUTTON=(By.XPATH, '//button[text()="Выход"]')     # Кнопка "Выход" в Личном Кабинете
