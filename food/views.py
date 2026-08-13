from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def Biriyani(request):
    return HttpResponse ("<h1>Chicken Biriyani is ready good to eat</h1>")

def Burger(request):
    return HttpResponse("<h1>Chicken burger is booked </h1>")