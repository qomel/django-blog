from django.shortcuts import render

from .models import Pizza, Topping
# Create your views here.
def index(request):
    """Strona dla aplikacji pizzas."""
    return render(request, 'pizzas/index.html')

def pizzas(request):
    """Wyświetla wszystkie pizze."""
    pizza = Pizza.objects.order_by('name')
    context = {'pizzas': pizza}
    return render(request, 'pizzas/pizza.html', context)

def toppings(request, pizza_id):
    """Wyświetla wszystkie dodatki do pizzy."""
    pizza = Pizza.objects.get(id=pizza_id)
    toppings = pizza.topping_set.all()
    context = {'pizza': pizza, 'toppings': toppings}
    return render(request, 'pizzas/toppings.html', context)