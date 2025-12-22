from django.contrib import admin
from django.urls import path
from templateapp import views

urlpatterns = [
    path('movies/',views.movies)
]
