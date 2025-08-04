# phpMyAdmin scrapper
## Описание
Это простой софт, который авторизуется в phpMyAdmin через http-запрос и извелкает данные таблицы `users` из БД `testDB`.

## Инструкция по использованию

### Простой запуск
1. Клонировать репозиторий 
    ```bash
   git clone https://github.com/kostant25/phpMyAdminScrapper.git
    ```
2. В папке `dist` запустить `main.exe`

### Редактирование и компиляция
1. Клонировать репозиторий 
    ```bash
   git clone https://github.com/kostant25/phpMyAdminScrapper.git
    ```
2. Создать виртуальное окружение
    ```bash
   python -m venv venv
    ```
3. Активировать виртуальное окружение (Windows)
   ```bash
   venv\Scripts\activate.bat
    ```
4. Установить библиотеки
    ```bash
   pip install -r requirements.txt
    ```
5. Редактируйте код и тестируйте
6. Чтобы забилдить exe-файл используйте команду
    ```bash
   pyinstaller --onefile ./src/main.py
    ```

## Примечание
Файлы сохраняются рядом с файлом из которого происходил запуск кода. Либо рядом с `main.py` или рядом с exe-файлом