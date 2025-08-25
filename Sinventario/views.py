from django.shortcuts import render, redirect

def principal(request):
    return render(request, 'paginas/menuprincipal.html', {'titulo': 'Inicio'})

def calculaFac(request):
    if request.method == 'POST':
        num = int(request.POST['num'])
        resultado = 1
        for i in range(1, num + 1):
            resultado *= i
        return render(request, 'paginas/factorial.html', {'resultado': resultado, 'num': num})
    return render(request, 'paginas/factorial.html')

def principal3(request):
    return render(request, 'paginas/menuprincipal.html', {'titulo': 'Menú Principal'})

def fibonacci(request):
    if request.method == 'POST':
        num = int(request.POST['num'])
        a, b = 0, 1
        resultado = []
        for _ in range(num):
            resultado.append(a)
            a, b = b, a + b
        return render(request, 'paginas/fibonacci.html', {'resultado': resultado, 'num': num})
    return render(request, 'paginas/fibonacci.html')

def invierte(request):
    resultado = None
    texto = ''
    if request.method == 'POST':
        texto = request.POST['texto']
        resultado = texto[::-1]
        return render(request, 'paginas/invierte.html', {'resultado': resultado, 'texto': texto})
    return render(request, 'paginas/invierte.html', {'texto': texto})

def productos(request):
    return render(request, 'paginas/productos.html', {'titulo': 'Productos'})

# Lista para almacenar las personas (simulación de base de datos)
datos = []

def datosPer(request):
    global datos
    if request.method == "POST":
        ci = request.POST.get("ci")
        pat = request.POST.get("pat")
        mat = request.POST.get("mat")
        nom = request.POST.get("nom")
        dir = request.POST.get("dir")
        fnac = request.POST.get("fnac")
        sal = request.POST.get("sal")
        if all([ci, pat, mat, nom, dir, fnac, sal]):
            persona = {
                "ci": ci,
                "pat": pat,
                "mat": mat,
                "nom": nom,
                "dir": dir,
                "fnac": fnac,
                "sal": sal
            }
            datos.append(persona)
    return render(request, "paginas/persona.html", {"datosper": datos})