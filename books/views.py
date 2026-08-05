from django.shortcuts import render

from rest_framework.views import APIView
from rest_framework.response import Response

from .models import Books
from .serializers import BooksSerializers


class BookListApi(APIView):
    def get(self, request):
        books = Books.objects.all()
        serializer = BooksSerializers(books, many=True)
        return Response(serializer.data)

    