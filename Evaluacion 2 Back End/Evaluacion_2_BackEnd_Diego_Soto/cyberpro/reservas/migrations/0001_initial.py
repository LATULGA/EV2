from django.db import migrations, models

class Migration(migrations.Migration):

    initial = True

    dependencies = [
    ]

    operations = [
        migrations.CreateModel(
            name='Reserva',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('nombre_cliente', models.CharField(max_length=100)),
                ('apellido_cliente', models.CharField(max_length=100)),
                ('email', models.EmailField(max_length=254)),
                ('telefono', models.CharField(max_length=15)),
                ('tiempo_reserva_horas', models.IntegerField(default=1, help_text='Tiempo en horas a reservar')),
                ('fecha_hora_inicio', models.DateTimeField()),
                ('pc_asignada', models.CharField(choices=[('PC-01', 'PC-01'), ('PC-02', 'PC-02'), ('PC-03', 'PC-03'), ('PC-04', 'PC-04'), ('PC-05', 'PC-05'), ('PC-06', 'PC-06'), ('PC-07', 'PC-07'), ('PC-08', 'PC-08'), ('PC-09', 'PC-09'), ('PC-10', 'PC-10')], default='PC-01', max_length=10)),
                ('estado', models.CharField(choices=[('P', 'Pendiente'), ('C', 'Confirmada'), ('F', 'Finalizada')], default='P', max_length=1)),
            ],
        ),
    ]
