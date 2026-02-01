from django.shortcuts import render

# Create your views here.
def index(request):
    """Strona główna aplikacji meal_plans."""
    return render(request, 'meal_plans/plans.html')
