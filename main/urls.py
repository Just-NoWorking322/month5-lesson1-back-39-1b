"""
Главный файл маршрутизации проекта (Root URLconf).

Что это такое:
Сюда поступает КАЖДЫЙ входящий HTTP-запрос к вашему сайту.
Django сверяет запрошенный URL со списком `urlpatterns` сверху вниз до первого совпадения.
"""

from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # ==========================================================================
    # ГЛАВНЫЕ ТОЧКИ ВХОДА (МАРШРУТЫ)
    # ==========================================================================
    
    # 1. Панель администратора Django
    # Доступна по адресу: http://127.0.0.1:8000/admin/
    path('admin/', admin.site.urls),

    # 2. Модуль API (приложение api)
    # Префикс 'api/' перенаправляет запросы в файл api/urls.py
    # Эндпоинты:
    #   - http://127.0.0.1:8000/api/hello/
    #   - http://127.0.0.1:8000/api/profile/
    path('api/', include("api.urls")), 

    # 3. Модуль задач (приложение task)
    # Префикс 'task/' перенаправляет запросы в файл task/urls.py
    # Эндпоинты:
    #   - http://127.0.0.1:8000/task/task/ (GET список, POST создание с валидацией)
    path('task/', include("task.urls")),

    # 4. Модуль книг (приложение books)
    # Префикс 'books/' перенаправляет запросы в файл books/urls.py
    # Эндпоинты:
    #   - http://127.0.0.1:8000/books/books/     (GET список всех книг, POST создание)
    #   - http://127.0.0.1:8000/books/books/1/   (GET, PUT, DELETE конкретной книги)
    path('books/', include("books.urls")),
]


# ==============================================================================
# СПРАВОЧНИК: КАК РАБОТАЕТ МАРШРУТИЗАЦИЯ В DJANGO
# ==============================================================================
#
# 1. ЗАЧЕМ НУЖНА ФУНКЦИЯ include():
#    Вместо того чтобы сваливать сотни путей всего сайта в один этот файл,
#    каждое приложение (api, books, task) хранит СВОИ пути в своем urls.py.
#    Функция include() «делегирует» обработку дальше в приложение.
#
#    Принцип «отрезания» префикса:
#    Запрос: http://127.0.0.1:8000/books/books/1/
#      1. main/urls.py видит совпадение с 'books/' -> отрезает 'books/'
#      2. Передает оставшийся хвостик 'books/1/' в books/urls.py
#      3. books/urls.py сопоставляет 'books/<int:pk>/' и вызывает BookDetailApi
#
# 2. РАЗДАЧА МЕДИА-ФАЙЛОВ (КАРТИНОК) ПРИ РАЗРАБОТКЕ (DEBUG = True):
#    Если пользователи загружают картинки (ImageField), в конец urlpatterns добавляют:
#    if settings.DEBUG:
#        urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

