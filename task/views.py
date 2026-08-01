from django.shortcuts import render

from rest_framework.views import APIView
from rest_framework.response import Response

from .models import Task

class TaskView(APIView):
    def get(self, request):
        return Response(Task.objects.values())

    def post(self, request):
        Task.objects.create(**request.data)
        return Response(Task.objects.values())    