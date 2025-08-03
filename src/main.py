import requests
from bs4 import BeautifulSoup

from src import settings
from src.auth import login_phpmyadmin
from src.fetch import fetch_users


session = requests.Session()

if not login_phpmyadmin(session):
    print('Ошибка авторизации')
    exit()

users_page = fetch_users(session)

# Достаем из таблицы нужные данные
thead = users_page.find('thead')
tbody = users_page.find('tbody')
users = []

ths = thead.find_all('th')
header = [th.get_text(strip=True) for th in ths if th.get('data-column')]

for row in tbody.find_all('tr'):
    tds = row.find_all('td')
    data_tds = [td.get_text(strip=True) for td in tds if td.get('data-type')]
    if len(data_tds) == len(header):
        users.append(dict(zip(header, data_tds)))

# Выводим данные в консоль
print(f'| id  | Имя{' ' * 27}|')
for user in users:
    print(f'| {user['id']}{' ' * (4 - len(user['id']))}| {user['name1']}{' ' * (30 - len(user['name1']))}|')


