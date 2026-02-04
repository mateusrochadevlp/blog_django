from django.shortcuts import render
from .models import Posts

def home(request): #irá renderizar essa pag, e passamos o valor de posts a ser percorrido.
    return render(request, 'blog/home.html', {'posts': Posts.objects.all()})

def about(request):
    return render(request, 'blog/about.html', {'title': 'about'})