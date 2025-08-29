from django.urls import path
from . import views

urlpatterns = [
    path('', views.login_view, name='login'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('logout/', views.logout_view, name='logout'),
    path('', views.principal, name='principal'),
    path('ejercicio1', views.calculaFac, name='fac'),
    path('menuprincipal/', views.principal3, name='menuprincipal'),
    path('factorial/', views.calculaFac, name='factorial'),  # Asegúrate de que esta línea esté presente
    path('fibonacci/', views.fibonacci, name='fibonacci'),
    path('invierte/', views.invierte, name='invierte'),
    path('productos/', views.productos, name='productos'),
    path('persona/', views.datosPer, name='per'),
]
