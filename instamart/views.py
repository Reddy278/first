from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def SoftDrink(request):
    return HttpResponse ("<h1>Soft Drink in not Available</h1>")

def IceCream(request):
    return HttpResponse("<h1> IceCream is expired</h1>")