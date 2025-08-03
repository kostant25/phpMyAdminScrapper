import requests
from bs4 import BeautifulSoup

# Settings
base_url = 'http://185.244.219.162/phpmyadmin/'
username = 'test'
password = 'JHFBdsyf2eg8*'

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

# ОТправляем post-запрос для авторизации
response = session.post(login_url, data=form_data)

if 'Home' in response.text:
    print('== Успешная авторизация ==')
else:
    print('== Авторизация не удалася ==')