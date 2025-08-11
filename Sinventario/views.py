from django.shortcuts import render
from django.http import HttpResponse

def principal(request):
    return HttpResponse("<h1>Página Principal</h1>")

def principal3(request):
    return render(request, "paginas/principal.html", {
        "resultado_fibo": None,
        "resultado_fact": None,
        "resultado_inv": None
    })

def p3(request):
    return render(request, "paginas/principal3.html")

def fibonacci(request):
    return render(request, "paginas/fibo.html")

def invi(request):
    return render(request, "paginas/invierte.html")

def factorial(request):
    return render(request, "paginas/factorial.html")

# NUEVA función calculadora
def calculadora(request):
    resultado_fibo = None
    resultado_fact = None
    resultado_inv = None

    if request.method == "POST":
        tipo = request.POST.get("tipo")

        # Calcular Fibonacci
        if tipo == "fibonacci":
            n = int(request.POST.get("num_fibo"))
            fibo = [0, 1]
            for i in range(2, n):
                fibo.append(fibo[-1] + fibo[-2])
            resultado_fibo = fibo[:n]

        # Calcular Factorial
        elif tipo == "factorial":
            n = int(request.POST.get("num_fact"))
            fact = 1
            for i in range(1, n + 1):
                fact *= i
            resultado_fact = fact

        # Invertir Número
        elif tipo == "invertir":
            num = request.POST.get("num_invertir")
            resultado_inv = str(num)[::-1]

    return render(request, "paginas/principal.html", {
        "resultado_fibo": resultado_fibo,
        "resultado_fact": resultado_fact,
        "resultado_inv": resultado_inv
    })
