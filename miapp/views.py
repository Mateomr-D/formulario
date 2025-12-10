from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Practica

# Vista de registro (formulario)
def formulario(request):
    if request.method == "POST":
        usern = request.POST.get("username")
        passw1 = request.POST.get("password1")
        passw2 = request.POST.get("password2")
        imagen_url = request.POST.get("imagen")

        if Practica.objects.filter(username=usern).exists():
            sms = "El nombre de usuario ya existe"
            sms2 = "Segundo mensaje"
            info = {
                  'infosms':sms,
                  'infosms2':sms2
            }
            return render(request, "formulario.html", info)
        # Validación básica
        if passw1 == passw2:
            # Guardar en la base de datos
            Practica.objects.create(
                username=usern,
                password=passw2,
                imagen=imagen_url
            )
            return redirect("login")
    return render(request, "formulario.html")


 # Vista de login
def login(request):
    if request.method == "POST":
        usern = request.POST.get("username")
        passw = request.POST.get("password")
        
        # Buscar el usuario en la base de datos
        try:
            usuario = Practica.objects.get(username=usern)
            # Verificar la contraseña
            if usuario.password == passw:
                # Login exitoso
                return redirect("usuarios")
            else:
              
                sms = "Contraseña incorrecta"
                sms2 = "Intenta de nuevo"
                info = {
                    'infosms': sms,
                    'infosms2': sms2
                }
                return render(request, "login.html", info)
        except Practica.DoesNotExist:
        
            sms = "El usuario no existe"
            sms2 = "Verifica tu nombre de usuario"
            info = {
                'infosms': sms,
                'infosms2': sms2
            }
            return render(request, "login.html", info)
    
    return render(request, "login.html")






def Vista1(request):
    return render(request, 'vista.html')


def Vista2(request):
    return render(request, 'vista2.html')


def usuarios(request):

    todos_usuarios = Practica.objects.all()
    context = {
        'usuarios': todos_usuarios
    }
    return render(request, 'usuarios.html', context)



def actualizar(request, id):
    usuario = Practica.objects.get(id=id)
    
    if request.method == "POST":
        nuevo_username = request.POST.get("username")
        nueva_password = request.POST.get("password")
        nueva_imagen = request.POST.get("imagen")
        
        usuario.username = nuevo_username
        
        if nueva_password:
            usuario.password = nueva_password
        
        usuario.imagen = nueva_imagen
        
        usuario.save()
        
        sms = "Datos actualizados correctamente"
        info = {
            'infosms': sms,
            'usuario': usuario
        }
        return render(request, "actualizar.html", info)
    
    context = {
        'usuario': usuario
    }
    return render(request, "actualizar.html", context)