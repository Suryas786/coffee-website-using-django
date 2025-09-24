from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Coffee

def home(request):
    coffee = Coffee.objects.all()
    return render(request, 'home.html', {'coffee':coffee})
    
