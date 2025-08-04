import csv
import json


def print_users(users):
    # Выводим данные в консоль
    if len(users) == 0:
        print('Пользователи не найдены')
        return
    print(f'| id  | Имя{' ' * 27}|')
    head = list(users[0].keys())

    for user in users:
        print(f'| {user[head[0]]}{' ' * (4 - len(user[head[0]]))}| {user[head[1]]}{' ' * (30 - len(user[head[1]]))}|')
