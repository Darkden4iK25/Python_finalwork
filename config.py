from dotenv import load_dotenv
import os

load_dotenv()


class Config:
    BASE_URL = os.getenv('https://poiskkino.dev/')
    TEST_USER_EMAIL = os.getenv('jarosur@yandex.ru')
    TEST_USER_PASSWORD = os.getenv('12345ZhmaeV#')
    API_TOKEN = os.getenv('5RGR04H-DZ3MQ7G-GPF94QW-RFRWXB0')
