from django.urls import path
from .views import *

urlpatterns = [
    path('home/',home,name='home'),
    path('display/',display,name='display'),
    path('update/<int:pk>/',update, name='update'),
    path('delete/<int:pk>/',delete,name='delete'),
    path('about/',about,name='about'),
]
