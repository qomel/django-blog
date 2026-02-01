"""Definiuje wzorce adresów URL dla aplikacji meal_plans."""
from django.urls import path

from . import views

app_name = 'meal_plans'
urlpatterns = [
    # Strona dla meal_plans
    path('', views.index, name='index'),
]