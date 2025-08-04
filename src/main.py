import requests

from src.scrapper.auth import login_phpmyadmin
from src.scrapper.fetch import fetch_users
from src.scrapper.parser import parse_users
from src.scrapper.utils import print_users, save_data, save_variant


def main():
    with requests.Session() as session:
        if not login_phpmyadmin(session):
            print('Ошибка авторизации')
            return
        users_page = fetch_users(session)
        users = parse_users(users_page)
        print_users(users)
        save_data(users, save_variant())

if __name__ == '__main__':
    main()
