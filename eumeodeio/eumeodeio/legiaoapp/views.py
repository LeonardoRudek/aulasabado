from django.shortcuts import render


# Create your views here.

from django.shortcuts import render

def index(request):
    return render(request, 'index.html')

def destino(request):
    return render(request, 'destino.html')

def galeria(request):
    return render(request, 'galeria.html')