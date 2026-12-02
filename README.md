# Лабораторная работа №3

Django-проект `blog` с моделью статей `Article`, регистрацией в административном приложении и страницей архива.

Среда: Python 3.15.2, Django 6.1.3. Для запуска используется уже созданное окружение ЛР2 (`lab2/.venv`).

## Подготовка базы

Открой терминал VS Code в папке `lab3/blog` и выполни:

```powershell
& "..\..\lab2\.venv\Scripts\python.exe" manage.py migrate
& "..\..\lab2\.venv\Scripts\python.exe" manage.py createsuperuser
```

## Запуск

```powershell
& "..\..\lab2\.venv\Scripts\python.exe" manage.py runserver 127.0.0.1:8002 --noreload
```

Главная страница архива: `http://127.0.0.1:8002/`. Административная панель: `http://127.0.0.1:8002/admin/`.

Создай три статьи в разделе Articles. Затем, находясь в папке `lab3`, запусти `python edit_database.py` (или укажи путь к Python из `lab2/.venv`). Скрипт напрямую через встроенный модуль `sqlite3` изменит текст одной статьи и заголовок другой, а затем добавит ещё одну запись.
