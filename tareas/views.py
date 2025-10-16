from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.http import Http404
from .models import Tarea
from .forms import TareaForm



@login_required
def lista_tareas(request):
 
    if request.user.groups.filter(name='Gestores').exists():
        tareas = Tarea.objects.all()
    else:
        
        tareas = Tarea.objects.filter(usuario=request.user)

    return render(request, "tareas/lista.html", {"tareas": tareas})



@login_required
def detalle_tarea(request, id):
    try:
        tarea = Tarea.objects.get(id=id, usuario=request.user)
    except Tarea.DoesNotExist:
        raise Http404("Tarea no encontrada")
    return render(request, "tareas/detalle.html", {"tarea": tarea})


@login_required
def agregar_tarea(request):
    if request.method == "POST":
        form = TareaForm(request.POST)
        if form.is_valid():
            nueva_tarea = form.save(commit=False)
            nueva_tarea.usuario = request.user
            nueva_tarea.save()
            return redirect("lista_tareas")
    else:
        form = TareaForm()
    return render(request, "tareas/agregar.html", {"form": form})


@login_required
def eliminar_tarea(request, id):
    try:
        # Si el usuario pertenece al grupo "Gestores", puede eliminar cualquiera
        if request.user.groups.filter(name='Gestores').exists():
            tarea = Tarea.objects.get(id=id)
        else:
            tarea = Tarea.objects.get(id=id, usuario=request.user)
    except Tarea.DoesNotExist:
        raise Http404("Tarea no encontrada")

    if request.method == "POST":
        tarea.delete()
        return redirect("lista_tareas")

    return render(request, "tareas/eliminar.html", {"tarea": tarea})



#  AUTENTICACIÓN
def registro(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            usuario = form.save()
            login(request, usuario)
            return redirect('lista_tareas')
    else:
        form = UserCreationForm()
    return render(request, 'tareas/registro.html', {'form': form})


def iniciar_sesion(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            usuario = form.get_user()
            login(request, usuario)
            return redirect('lista_tareas')
    else:
        form = AuthenticationForm()
    return render(request, 'tareas/login.html', {'form': form})


def cerrar_sesion(request):
    logout(request)
    return redirect('login')
