from django.shortcuts import render, get_object_or_404

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import Books
from .serializers import BooksSerializers


# ==============================================================================
# 1. APIView: СПИСОК КНИГ (GET) И СОЗДАНИЕ КНИГИ (POST)
# ==============================================================================
class BookListApi(APIView):
    # GET: Получение всех книг из базы
    def get(self, request):
        books = Books.objects.all()
        serializer = BooksSerializers(books, many=True)  # many=True обязательно для списка!
        return Response(serializer.data, status=status.HTTP_200_OK)

    # POST: Добавление новой книги
    def post(self, request):
        serializer = BooksSerializers(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# ==============================================================================
# 2. APIView: РАБОТА С ОДНОЙ КНИГОЙ ПО ID (GET, PUT, DELETE)
# ==============================================================================
class BookDetailApi(APIView):
    # GET: Получить информацию об одной книге
    def get(self, request, pk):
        book = get_object_or_404(Books, pk=pk)
        serializer = BooksSerializers(book)
        return Response(serializer.data, status=status.HTTP_200_OK)

    # PUT: Обновить данные книги
    def put(self, request, pk):
        book = get_object_or_404(Books, pk=pk)
        serializer = BooksSerializers(book, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    # DELETE: Удалить книгу из базы
    def delete(self, request, pk):
        book = get_object_or_404(Books, pk=pk)
        book.delete()
        return Response({"message": "Книга успешно удалена"}, status=status.HTTP_204_NO_CONTENT)


# ==============================================================================
# СПРАВОЧНИК: КАКИЕ ЕЩЕ БЫВАЮТ СПОСОБЫ НАПИСАНИЯ VIEWS В DRF
# ==============================================================================
#
# ВАРИАНТ 2: generics (готовенькие классы DRF - сокращают весь код выше до 6 строк)
# ------------------------------------------------------------------------------
# from rest_framework import generics
#
# class BookListCreateApi(generics.ListCreateAPIView):
#     queryset = Books.objects.all()
#     serializer_class = BooksSerializers
#
# class BookDetailApi(generics.RetrieveUpdateDestroyAPIView):
#     queryset = Books.objects.all()
#     serializer_class = BooksSerializers
#
# ------------------------------------------------------------------------------
# ВАРИАНТ 3: ModelViewSet (весь CRUD в ОДНОМ классе!)
# ------------------------------------------------------------------------------
# from rest_framework.viewsets import ModelViewSet
#
# class BookViewSet(ModelViewSet):
#     queryset = Books.objects.all()
#     serializer_class = BooksSerializers
