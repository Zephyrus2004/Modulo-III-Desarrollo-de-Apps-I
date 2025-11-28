from django.shortcuts import render

# Create your views here.
# actividades/views.py

from django.views.generic import ListView
from .models import Tarea # Asegúrate que importas el modelo Tarea

class ListaActividades(ListView): # <--- ¡ESTA CLASE DEBE EXISTIR!
    model = Tarea
    template_name = 'actividades/lista_tareas.html' 
    context_object_name = 'tareas'
    
    def get_queryset(self):
        # Filtra para obtener solo las tareas que NO están completadas
        return Tarea.objects.filter(completada=False).order_by('fecha_creacion')