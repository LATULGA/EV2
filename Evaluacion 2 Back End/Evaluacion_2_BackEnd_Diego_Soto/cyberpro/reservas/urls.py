from django.urls import path
from . import views

urlpatterns = [
    path('', views.crear_reserva, name='crear_reserva'),
    path('gracias/', views.pagina_gracias, name='pagina_gracias'),
]