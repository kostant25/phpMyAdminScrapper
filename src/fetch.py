from bs4 import BeautifulSoup

from src import settings


def fetch_users(session):
    db_url = f'index.php?route=/sql&server=1&db={settings.DB_NAME}&table={settings.TABLE_NAME}'
    resp = session.get(settings.BASE_URL + db_url)
    return resp.text