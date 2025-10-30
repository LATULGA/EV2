from django import forms
from .models import Reserva

class ReservaForm(forms.ModelForm): 
    
    fecha_hora_inicio = forms.DateTimeField(
        widget=forms.DateTimeInput(attrs={'type': 'datetime-local'}),
        label="Fecha y Hora de Inicio"
    )

    class Meta:
        model = Reserva
        fields = [
            'nombre_cliente',         
            'apellido_cliente',       
            'email',                  
            'telefono',               
            'tiempo_reserva_horas',   
            'fecha_hora_inicio', 
            'pc_asignada' 
        ]
        
        labels = {
            'tiempo_reserva_horas': 'Tiempo a reservar (Horas)',
            'pc_asignada': 'PC Asignada (Ej: PC-01)',
        }