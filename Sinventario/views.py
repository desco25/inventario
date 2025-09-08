from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Producto,Cliente

USUARIO = "admin"
CONTRASENA = "1234"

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
    if 'datos' not in request.session:
        request.session['datos'] = []
    datos = request.session['datos']

    if request.method == "POST":
        action = request.POST.get("action")
        if action == "guardar":
            ci = request.POST.get("ci")
            pat = request.POST.get("pat")
            mat = request.POST.get("mat")
            nom = request.POST.get("nom")
            dir = request.POST.get("dir")
            fnac = request.POST.get("fnac")
            sal = request.POST.get("sal")
            cargo = request.POST.get("cargo")
            telefono = request.POST.get("telefono")
            if all([ci, pat, mat, nom, dir, fnac, sal, cargo, telefono]):
                try:
                    sal = float(sal)  # Convertir salario a float
                    # Verificar si la persona con esa CI ya existe
                    if not any(persona['ci'] == ci for persona in datos):
                        persona = {
                            "ci": ci,
                            "pat": pat,
                            "mat": mat,
                            "nom": nom,
                            "dir": dir,
                            "fnac": fnac,
                            "sal": sal,
                            "cargo": cargo,
                            "telefono": telefono
                        }
                        datos.append(persona)
                        request.session['datos'] = datos  # Guardar cambios en la sesión
                except ValueError:
                    pass  # Manejar si el salario no es un número válido
            else:
                # Manejar si algún campo está vacío
                pass
    # Calcular datos de la planilla para cada persona
    planilla_data = []
    for persona in datos:
        afp = persona['sal'] * 0.1271
        iva = persona['sal'] * 0.13
        total_descuento = afp + iva
        liquido = persona['sal'] - total_descuento
        planilla_data.append({
            'ci': persona['ci'],
            'nombre_completo': f"{persona['pat']} {persona['mat']} {persona['nom']}",
            'salario': persona['sal'],
            'afp': round(afp, 2),
            'iva': round(iva, 2),
            'total_descuento': round(total_descuento, 2),
            'liquido': round(liquido, 2)
        })
    return render(request, "paginas/persona.html", {"datosper": datos, "planilla_data": planilla_data})



def login_view(request):
    if request.method == "POST":
        usuario = request.POST.get("usuario")
        contrasena = request.POST.get("contrasena")

        if usuario == USUARIO and contrasena == CONTRASENA:
            request.session['usuario'] = usuario  # Guardamos en sesión
            return redirect('dashboard')
        else:
            messages.error(request, "Usuario o contraseña incorrectos.")
            return redirect('login')

    return render(request, "login.html")


def dashboard(request):
    # Validar si hay sesión activa
    if 'usuario' not in request.session:
        messages.warning(request, "Primero inicia sesión.")
        return redirect('login')

    return render(request, "paginas/menuprincipal.html", {"usuario": request.session['usuario']})


def logout_view(request):
    # Cerrar sesión
    request.session.flush()
    messages.info(request, "Sesión cerrada correctamente.")
    return redirect('login')

def index(request):
    return render(request, "productos/index.html",{"productos1":Producto})