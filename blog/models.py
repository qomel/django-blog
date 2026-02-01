from django.db import models

# Create your models here.
class Topic(models.Model):
    """Teamt poznwany przez użytkownika."""
    text = models.CharField(max_length=200)
    date_added = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        """Zwraca reprezentację tekstową modelu."""
        return self.text
    
class Entry(models.Model):
    """Konkretne informacje o danym temacie."""
    topic = models.ForeignKey(Topic, on_delete=models.CASCADE)
    text = models.TextField()
    date_added = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name_plural = 'entries'
    
    def __str__(self):
        """Zwraca reprezentacje modleu w postaci ciagu tekstowego i po 50 znakach
        daje ..."""
        if len(self.text) > 50:
            return f"{self.text[:50]}..."
        else:
            return self.text