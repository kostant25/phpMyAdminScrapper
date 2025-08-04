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


def save_variant():
    print('Сохранить данные?')
    print('1. Сохранить')
    print('0. Выйти')
    user_answer = input()
    if user_answer == '1':
        print('Выберете формат для сохранения:')
        print('1. JSON')
        print('2. CSV')
        print('0. Выйти')
        user_answer = input()
        return user_answer
    elif user_answer == '0':
        return user_answer
    print('Такого варианта нет, данные не сохранятся')
    return '0'


def save_data(users, var='1'):
    if var == '0':
        return
    if var == '1':
        with open('users.json', 'w', encoding='utf-8') as f:
            json.dump(users, f, ensure_ascii=False, indent=4)
        print('Файл сохранен.')
    if var == '2':
        with open('users.csv', 'w', newline='', encoding='utf-8') as file:
            writer = csv.DictWriter(file, fieldnames=users[0].keys())
            writer.writeheader()
            writer.writerows(users)
        print('Файл сохранен.')
