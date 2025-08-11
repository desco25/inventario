from django.urls import path
from . import views

urlpatterns = [
    path('', views.principal, name='principal'),
    path('principal3', views.principal3, name='principal3'),

]
