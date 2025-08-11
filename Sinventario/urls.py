from django.urls import path
from . import views

urlpatterns = [
    path('', views.principal3, name='principal'),
    path('p3/', views.p3, name='p3'),
    path('invi/', views.invi, name='invi'),
    path('factorial/', views.factorial, name='factorial'),
    path('fibonacci/', views.fibonacci, name='fibo'),
    path('calcular/', views.calculadora, name='calc'),
]
