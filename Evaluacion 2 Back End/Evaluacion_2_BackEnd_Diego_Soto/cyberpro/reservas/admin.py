from django.contrib import admin
from .models import Reserva 

class ReservaAdmin(admin.ModelAdmin):
    list_display = ('nombre_cliente', 'pc_asignada', 'fecha_hora_inicio', 'tiempo_reserva_horas', 'estado')
    
    list_filter = ('estado', 'pc_asignada') 
    
    search_fields = ('nombre_cliente', 'email', 'telefono') 
    
    list_editable = ('estado',) 
    
admin.site.register(Reserva, ReservaAdmin)