from django.shortcuts import render

from .models import Topic

# Create your views here.
def index(request):
        """Strona główna aplikacji blog."""
        return render(request, 'blog/index.html')
    
def topics(request):
    """Wyświetla wszystkie tematy."""
    topics = Topic.objects.order_by('date_added')
    context = {'topics': topics}
    return render(request, 'blog/topics.html', context)

def topic(request, topic_id):
    """Wyświetla pojedynczy temat i wszystkie jego wpisy."""
    topic = Topic.objects.get(id=topic_id)
    entires = topic.entry_set.order_by('-date_added')
    context = {'topic': topic, 'entries': entires}
    return render(request, 'blog/topic.html', context)