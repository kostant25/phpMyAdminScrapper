def print_users(users):
    # Выводим данные в консоль
    if len(users) == 0:
        print('Пользователи не найдены')
        return
    print(f'| id  | Имя{' ' * 27}|')
    for user in users:
        print(f'| {user['id']}{' ' * (4 - len(user['id']))}| {user['name1']}{' ' * (30 - len(user['name1']))}|')