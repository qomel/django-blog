from django.db import models

# Create your models here.
class Pizza(models.Model):
    """Model reprezentujący pizzę."""
    name = models.CharField(max_length=100)
    
    def __str__(self):
        """Zwraca reprezentację tekstową modelu."""
        return self.name

class Topping(models.Model):
    """Model reprezentujący dodatek do pizzy."""
    pizza = models.ForeignKey(Pizza, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    
    def __str__(self):
        """Zwraca reprezentację tekstową modelu."""
        return f"{self.pizza.name}: {self.name}"