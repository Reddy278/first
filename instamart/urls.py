from instamart.views import *
from django.urls import path
app_name='somethingsomething'
urlpatterns=[
    path('SoftDrink/',SoftDrink,name='SoftDrink'),
    path('IceCream/',IceCream,name='IceCream'),
]