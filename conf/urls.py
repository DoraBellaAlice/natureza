from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('projetos/', views.projetos, name='projetos' ),
]