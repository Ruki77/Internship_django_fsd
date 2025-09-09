"""
URL configuration for MyfirstApp project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.http import JsonResponse, HttpResponse
from django.shortcuts import render
from django.contrib import admin
from django.urls import path
from .views import portfolio

#views
def user_detail(request):
    return JsonResponse({"name":"Vivek"})

def homepage(request):
    return HttpResponse("<h1>welcome to home </h1>")


urlpatterns = [
    path('', homepage),
    path('admin/', admin.site.urls),
    path('user/', user_detail),
    path('portfolio/', portfolio, name='index')
]
