


from django.shortcuts import render
from django.http import HttpResponse

def principal (request):
    return HttpResponse("<h1> PAGINA DE PRUEBA <h1>")

