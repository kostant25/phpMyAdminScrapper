from bs4 import BeautifulSoup

from src.scrapper import settings


def login_phpmyadmin(session):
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

    return 'route=/logout' in response.text or 'Log out' in response.text or 'logout.php' in response.text or 'Выход' in response.text