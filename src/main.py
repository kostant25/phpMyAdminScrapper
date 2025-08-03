import requests
from bs4 import BeautifulSoup

from src import settings
from src.auth import login_phpmyadmin

# Settings
db_url = f'index.php?route=/sql&server=1&db={settings.DB_NAME}&table={settings.TABLE_NAME}'

session = requests.Session()

if not login_phpmyadmin(session):
    print('Ошибка авторизации')
    exit()

# Получаем страницу с пользователями
db_page = session.get(settings.BASE_URL + db_url)
soup = BeautifulSoup(db_page.text, 'html.parser')
# Сохраняем данные таблицы
table = soup.find('table', class_='table_results')

if not table:
    print('Не удалось найти данные таблицы')
    exit()

# Достаем из таблицы нужные данные
thead = table.find('thead')
tbody = table.find('tbody')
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


