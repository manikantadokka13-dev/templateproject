from django.contrib import admin
from django.urls import path
from webapp import views

urlpatterns = [
    path('webapp/',views.web , name='home'),
    path('webapp/nav/',views.about,name='about'),
    path('content/',views.content ,name='content')
]