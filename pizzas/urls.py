"""Defines wzorce adresów URL dla aplikacji pizzas."""
from django.urls import path

from . import views

app_name = 'pizzas'
urlpatterns = [
    # Strona dla pizzas
    path('', views.index, name='index'),
    path('pizza/', views.pizzas, name='pizza'),
    path('pizza/<int:pizza_id>/', views.toppings, name='toppings'),
    
]