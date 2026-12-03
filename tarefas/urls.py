
from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),

    # Login e cadastro
    path('login/', views.login, name='login'),
    path('logout/', views.logout, name='logout'),
    path('cadastro/', views.cadastro, name='cadastro'),

    # Área administrativa
    path('pacientes/', views.listar_pacientes, name='listar_pacientes'),

    # Área do paciente
    path('area-paciente/', views.area_paciente, name='area_paciente'),

    # Agendamento de consultas
    path('agendar-consulta/', views.agendar_consulta, name='agendar_consulta'),

    # Cancelamento de consultas
    path(
        'cancelar-consulta/<int:consulta_id>/',
        views.cancelar_consulta,
        name='cancelar_consulta'
    ),
]
