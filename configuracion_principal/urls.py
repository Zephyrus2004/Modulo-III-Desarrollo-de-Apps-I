# configuracion_principal/urls.py

# ... (Líneas 1 a 18 sin modificar)

from django.contrib import admin
from django.urls import path, include # <--- CAMBIO 1: Agrega 'include'

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('actividades.urls')), # <--- CAMBIO 2: Añade la ruta de la aplicación
]