import requests
from bs4 import BeautifulSoup

from src import settings
from src.auth import login_phpmyadmin
from src.fetch import fetch_users
from src.parser import parse_users

session = requests.Session()

if not login_phpmyadmin(session):
    print('Ошибка авторизации')
    exit()

users_page = fetch_users(session)
users = parse_users(users_page)

# Выводим данные в консоль
print(f'| id  | Имя{' ' * 27}|')
for user in users:
    print(f'| {user['id']}{' ' * (4 - len(user['id']))}| {user['name1']}{' ' * (30 - len(user['name1']))}|')


