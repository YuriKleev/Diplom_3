from faker import Faker
from random import randint

faker = Faker()

def generate_registration_data(password_length):     # генератор тестовых данных (имя, Email, пароль)
    name = faker.first_name()
    email = 'yuri_kleev_35_'+str(randint(100,9999))+'@ya.ru'
    password = faker.password(length=password_length, special_chars=True, digits=True, upper_case=True, lower_case=True)
    return name, email, password
