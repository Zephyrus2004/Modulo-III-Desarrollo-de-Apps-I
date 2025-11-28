# actividades/urls.py

from django.urls import path
from .views import ListaActividades

urlpatterns = [
    path('', ListaActividades.as_view(), name='lista'),
]