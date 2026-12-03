from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('login/', views.login, name='login'),
    path('logout/', views.logout, name='logout'),
    path('cadastro/', views.cadastro, name='cadastro'),
    path('pacientes/', views.listar_pacientes, name='listar_pacientes'),
]


from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),

    path('login/', views.login, name='login'),
    path('logout/', views.logout, name='logout'),
    path('cadastro/', views.cadastro, name='cadastro'),

    path('pacientes/', views.listar_pacientes, name='listar_pacientes'),

    path('area-paciente/', views.area_paciente, name='area_paciente'),

    path('agendar-consulta/', views.agendar_consulta, name='agendar_consulta'),

    path(
        'cancelar-consulta/<int:consulta_id>/',
        views.cancelar_consulta,
        name='cancelar_consulta'
    ),
]
