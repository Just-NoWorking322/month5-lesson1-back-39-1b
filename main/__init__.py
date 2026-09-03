"""
ФАЙЛ __init__.py

Что это такое:
Служебный файл Python (Dunder-файл: Double Underscore).
Его главная задача — сказать интерпретатору Python:
«Эта папка является ПАКЕТОМ (Package), из нее можно импортировать модули».

Благодаря наличию этого файла работают такие импорты:
    from main.settings import BASE_DIR
    from books.models import Books

Почему он пустой по умолчанию:
Для работы импортов достаточно просто факта наличия этого файла в папке.

Что в него иногда пишут в реальных проектах:
1. Подключение Celery (асинхронных задач):
   from .celery import app as celery_app
   __all__ = ('celery_app',)

2. Версия приложения/пакета:
   __version__ = '1.0.0'

3. Упрощение импортов (внутри books/__init__.py):
   from .models import Books
   # и тогда в других файлах можно писать: from books import Books
"""
