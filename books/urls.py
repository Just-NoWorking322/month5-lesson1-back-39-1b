from django.urls import path
from .views import BookListApi, BookDetailApi

# Пространство имен (namespace) для приложения books
app_name = 'books'

urlpatterns = [
    # ==========================================================================
    # ОСНОВНЫЕ МАРШРУТЫ ДЛЯ APIVIEW:
    # ==========================================================================
    # 1. Список всех книг и добавление новой:
    #    GET  http://127.0.0.1:8000/books/books/ -> возвращает список всех книг
    #    POST http://127.0.0.1:8000/books/books/ -> создает новую книгу
    path('books/', BookListApi.as_view(), name='book-list'),

    # 2. Операции с конкретной книгой по ее числовому ID (pk):
    #    GET    http://127.0.0.1:8000/books/books/1/ -> получить книгу #1
    #    PUT    http://127.0.0.1:8000/books/books/1/ -> обновить книгу #1
    #    DELETE http://127.0.0.1:8000/books/books/1/ -> удалить книгу #1
    path('books/<int:pk>/', BookDetailApi.as_view(), name='book-detail'),
]

# ==============================================================================
# СПРАВОЧНИК ПО URLS И РОУТЕРАМ (ШПАРГАЛКА):
# ==============================================================================
#
# 1. ЗАЧЕМ НУЖЕН .as_view()?
#    Django на уровне ядра работает только с функциями (request -> response).
#    Метод .as_view() превращает класс APIView в вызываемую функцию и автоматически
#    направляет запрос в def get(), def post(), def put(), def delete().
#
# 2. ТИПЫ КОНВЕРТЕРОВ В path():
#    <int:pk>     - только положительные целые числа (1, 2, 100)
#    <str:slug>   - любая строка без символа '/'
#    <slug:slug>  - буквы, цифры, дефис (например: 'harry-potter')
#    <uuid:uuid>  - уникальный идентификатор формата UUID
#
# 3. ЕСЛИ ИСПОЛЬЗУЕТСЯ ModelViewSet, ПУТИ ГЕНЕРИРУЮТСЯ АВТОМАТИЧЕСКИ ЧЕРЕЗ РОУТЕР:
#    from rest_framework.routers import DefaultRouter
#    from .views import BookViewSet
#
#    router = DefaultRouter()
#    router.register(r'books', BookViewSet, basename='books')
#    urlpatterns = router.urls
