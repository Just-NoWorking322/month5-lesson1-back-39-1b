"""
WSGI (Web Server Gateway Interface) конфигурация для проекта main.

Что это такое:
WSGI — это синхронный стандарт взаимодействия между веб-сервером (Nginx, Gunicorn, uWSGI)
и кодом на Python (Django).

Как это работает в продакшене:
1. Пользователь делает запрос через браузер или мобильное приложение (например, GET /books/books/).
2. Внешний веб-сервер Nginx принимает запрос и передает его WSGI-серверу (например, Gunicorn).
3. Gunicorn вызывает объект `application` из этого файла.
4. Django прогоняет запрос по цепочке: settings -> middleware -> urls -> views -> models -> response.

Команда для запуска на боевом сервере (Production):
    gunicorn main.wsgi:application --bind 0.0.0.0:8000
"""

import os

from django.core.wsgi import get_wsgi_application

# 1. Связываем окружение с файлом настроек проекта:
# Сообщает Django, где искать базу данных, список приложений INSTALLED_APPS и главный файл urls.py.
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'main.settings')

# 2. Создаем вызываемый объект приложения (WSGI callable):
# Именно к этой переменной 'application' подключается веб-сервер.
application = get_wsgi_application()

