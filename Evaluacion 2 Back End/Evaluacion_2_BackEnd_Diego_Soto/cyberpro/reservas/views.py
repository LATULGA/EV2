from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import ReservaForm 

def crear_reserva(request):
    if request.method == 'POST':
        form = ReservaForm(request.POST)
        if form.is_valid():
            form.save() 
            return redirect('pagina_gracias') 
    
    else:
        form = ReservaForm()

    return render(request, 'reservas/formulario_reserva.html', {'form': form})

def pagina_gracias(request):
    return render(request, 'reservas/gracias.html')