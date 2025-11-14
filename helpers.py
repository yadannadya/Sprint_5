import random
from faker import Faker

faker = Faker()

def random_email():
    email = f"nadyapodlesnaya34{random.randint(100, 999)}@gmail.com"
    return email

def random_name():
    name = faker.first_name()
    return name

def random_password():
    password = faker.password(length=random.randint(6,12), special_chars=True, digits=True, upper_case=True, lower_case=True)
    return password
