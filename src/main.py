import requests
from bs4 import BeautifulSoup

from src import settings

# Settings
db_url = f'index.php?route=/sql&server=1&db={settings.DB_NAME}&table={settings.TABLE_NAME}'

session = requests.Session()

# Получаем страницу авторизации
login_page = session.get(settings.BASE_URL)
soup = BeautifulSoup(login_page.text, 'html.parser')

# Получаем скрытые поля
inputs = soup.find_all('input', {'type': 'hidden'})
form_data = {inp.get('name'): inp.get('value') for inp in inputs if inp.get('name')}
# Добавляем логин и пароль в форму входа
form_data['pma_username'] = settings.USERNAME
form_data['pma_password'] = settings.PASSWORD

# Получаем путь для запроса авторизации
login_action = soup.find('form').get('action')
if login_action.startswith('/'):
    login_url = settings.BASE_URL.rstrip('/') + login_action
else:
    login_url = settings.BASE_URL + login_action

# Отправляем post-запрос для авторизации
response = session.post(login_url, data=form_data)

if 'Home' in response.text:
    print('== Успешная авторизация ==')
else:
    print('== Авторизация не удалася ==')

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


