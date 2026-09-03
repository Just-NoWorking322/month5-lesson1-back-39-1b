"""
ASGI (Asynchronous Server Gateway Interface) конфигурация для проекта main.

Что это такое:
ASGI — это современный асинхронный стандарт взаимодействия между веб-сервером
(Uvicorn, Daphne) и кодом на Python (Django).

Отличия от WSGI:
1. WSGI — синхронный: 1 запрос = 1 поток. Подходит для классических REST API и сайтов.
2. ASGI — асинхронный: использует Event Loop (async/await). Поддерживает протокол WebSockets,
   долгоживущие соединения, стриминг данных и фоновые обновления без блокировки сервера.

Когда переходить на ASGI:
- Когда в проекте нужны WebSockets (живые чаты, онлайн-уведомления через Django Channels).
- Когда пишутся асинхронные вьюшки: `async def get(self, request): ...`.

Команда для запуска на боевом сервере (Production):
    uvicorn main.asgi:application --host 0.0.0.0 --port 8000
"""

import os

from django.core.asgi import get_asgi_application

# 1. Связываем окружение с файлом настроек settings.py:
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'main.settings')

# 2. Создаем асинхронную точку входа (ASGI callable):
# Именно к этой переменной 'application' подключаются асинхронные серверы (Uvicorn, Daphne).
application = get_asgi_application()

