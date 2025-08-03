import requests
from bs4 import BeautifulSoup

# Settings
base_url = 'http://185.244.219.162/phpmyadmin/'
username = 'test'
password = 'JHFBdsyf2eg8*'
db_url = 'index.php?route=/sql&server=1&db=testDB&table=users'

session = requests.Session()

# Получаем страницу авторизации
login_page = session.get(base_url)
soup = BeautifulSoup(login_page.text, 'html.parser')

# Получаем скрытые поля
inputs = soup.find_all('input', {'type': 'hidden'})
form_data = {inp.get('name'): inp.get('value') for inp in inputs if inp.get('name')}
# Добавляем логин и пароль в форму входа
form_data['pma_username'] = username
form_data['pma_password'] = password

# Получаем путь для запроса авторизации
login_action = soup.find('form').get('action')
if login_action.startswith('/'):
    login_url = base_url.rstrip('/') + login_action
else:
    login_url = base_url + login_action

# Отправляем post-запрос для авторизации
response = session.post(login_url, data=form_data)

if 'Home' in response.text:
    print('== Успешная авторизация ==')
else:
    print('== Авторизация не удалася ==')

db_page = session.get(base_url + db_url)
soup = BeautifulSoup(db_page.text, 'html.parser')
table = soup.find('table', class_='table_results')

if not table:
    print('Не удалось найти данные таблицы')
    exit()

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

print(users)


