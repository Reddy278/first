from food.views import *
from django.urls import path
app_name='something'
urlpatterns=[
    path('Biriyani/',Biriyani,name='Biriyani'),
    path('Burger/',Burger,name='Burger'),
]