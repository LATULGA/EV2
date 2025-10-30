from django.db import models

OPCIONES_PC = [
    ('PC-01', 'PC-01'),
    ('PC-02', 'PC-02'),
    ('PC-03', 'PC-03'),
    ('PC-04', 'PC-04'),
    ('PC-05', 'PC-05'),
    ('PC-06', 'PC-06'),
    ('PC-07', 'PC-07'),
    ('PC-08', 'PC-08'),
    ('PC-09', 'PC-09'),
    ('PC-10', 'PC-10'),
]

ESTADOS_RESERVA = [
    ('P', 'Pendiente'),
    ('C', 'Confirmada'),
    ('F', 'Finalizada'),
]

class Reserva(models.Model):
    nombre_cliente = models.CharField(max_length=100)
    apellido_cliente = models.CharField(max_length=100)
    email = models.EmailField()
    telefono = models.CharField(max_length=15)

    tiempo_reserva_horas = models.IntegerField(default=1, help_text="Tiempo en horas a reservar") 
    fecha_hora_inicio = models.DateTimeField()
    
    pc_asignada = models.CharField(
        max_length=10, 
        choices=OPCIONES_PC, 
        default='PC-01'
    )
    
    estado = models.CharField(
        max_length=1, 
        choices=ESTADOS_RESERVA, 
        default='P'
    )

    def __str__(self):
        return f"Reserva de {self.nombre_cliente} para {self.pc_asignada}"