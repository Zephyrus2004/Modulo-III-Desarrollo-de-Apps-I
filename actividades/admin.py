from django.contrib import admin

# Register your models here.
# actividades/admin.py

from django.contrib import admin
from .models import Tarea # 1. Importa tu modelo

# 2. Registra el modelo para que aparezca en el administrador
admin.site.register(Tarea)