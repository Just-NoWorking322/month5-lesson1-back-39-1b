from django.urls import path

from .views import (
    HelloApiView, Profile,
    hello_api_func, profile_func
)

urlpatterns = [
    # 1. Через классы (ОБЯЗАТЕЛЬНО пишется .as_view()):
    path('hello/', HelloApiView.as_view(), name='hello-class'),
    path('profile/', Profile.as_view(), name='profile-class'),

    # 2. Через функции (передаются напрямую БЕЗ .as_view()):
    path('hello-func/', hello_api_func, name='hello-func'),
    path('profile-func/', profile_func, name='profile-func'),
]

