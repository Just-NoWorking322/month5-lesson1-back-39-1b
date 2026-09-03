from django.shortcuts import render

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.decorators import api_view


# ==============================================================================
# ВАРИАНТ 1: ЧЕРЕЗ КЛАССЫ (Class-Based Views - APIView)
# ==============================================================================
class HelloApiView(APIView):
    def get(self, request):
        return Response({
            "message": "я Джанго Рест Фреймворк"
        })

class Profile(APIView):
    def get(self, request):
        return Response({
            "name": "Alisher",
            "age": "19",
            "group": "39-1B"
        })


# ==============================================================================
# ВАРИАНТ 2: ЧЕРЕЗ ФУНКЦИИ (Function-Based Views - FBV)
#
# В DRF для функций ОБЯЗАТЕЛЬНО используется декоратор @api_view(['МЕТОДЫ']).
# Он превращает обычную Python-функцию в эндпоинт DRF с поддержкой Browsable API,
# request.data и объекта Response.
# ==============================================================================

@api_view(['GET'])
def hello_api_func(request):
    """Функциональный аналог HelloApiView"""
    return Response({
        "message": "я Джанго Рест Фреймворк (через функцию)"
    })


@api_view(['GET'])
def profile_func(request):
    """Функциональный аналог Profile"""
    return Response({
        "name": "Alisher",
        "age": "19",
        "group": "39-1B"
    })