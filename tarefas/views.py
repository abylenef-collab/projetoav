from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.db import transaction
from django.shortcuts import render, redirect, get_object_or_404
from .forms import CadastroForms
from .models import Perfil
from .models import Perfil, Consulta
from .forms import CadastroForms, AgendamentoForm



# Dados temporários



def index(request):
    return redirect('login')


def login(request):
    # quem já está logado não precisa ver a tela de login
    if request.user.is_authenticated:
       return redirect('area_paciente')

    if request.method == 'POST':
        email = request.POST.get('email', '').strip().lower()
        senha = request.POST.get('password', '')

        # confere e-mail e senha no banco (o e-mail é o username)
        usuario = authenticate(request, username=email, password=senha)

        if usuario is not None:
            auth_login(request, usuario)
            # sem "Lembrar de mim": a sessão acaba ao fechar o navegador
            if not request.POST.get('lembrar'):
                request.session.set_expiry(0)
            return redirect('listar_pacientes')

        messages.error(request, 'E-mail ou senha incorretos.')

    return render(request, 'tarefas/tarefas.html')


def logout(request):
    auth_logout(request)
    return redirect('login')


@login_required
def listar_pacientes(request):
    pacientes = Perfil.objects.select_related('usuario').all()

    return render(
        request,
        'tarefas/listar_pacientes.html',
        {'pacientes': pacientes}
    )

def cadastro(request):
    if request.user.is_authenticated:
        return redirect('listar_pacientes')

    if request.method == 'POST':
        form = CadastroForms(request.POST)

        if form.is_valid():
            dados = form.cleaned_data

            try:
                with transaction.atomic():

                    usuario = User.objects.create_user(
                        username=dados['email'].strip().lower(),
                        email=dados['email'].strip().lower(),
                        first_name=dados['nome'],
                        password=dados['senha'],
                    )

                    Perfil.objects.create(
                        usuario=usuario,
                        telefone=dados['telefone'],
                        cpf=dados['cpf'],
                        data_nascimento=dados['data_nascimento'],
                        rua=dados['rua'],
                        numero=dados['numero'],
                        cep=dados['cep'],
                        bairro=dados['bairro'],
                        cidade=dados['cidade'],
                    )

                # Autentica automaticamente o novo usuário
                auth_login(request, usuario)

                # Notificação de sucesso
                messages.success(
                    request,
                    'Cadastro realizado com sucesso! Bem-vindo à UBS Web.'
                )

                # Redireciona para a lista de pacientes
                return redirect('listar_pacientes')

            except Exception:
                messages.error(
                    request,
                    'Não foi possível concluir o cadastro. Verifique os dados e tente novamente.'
                )

    else:
        form = CadastroForms()

    return render(
        request,
        'tarefas/cadastro.html',
        {'form': form}
    )

@login_required
def area_paciente(request):
    perfil = get_object_or_404(
        Perfil,
        usuario=request.user
    )

    consultas = Consulta.objects.filter(
        paciente=perfil
    ).order_by('-data_hora')

    return render(
        request,
        'tarefas/area_paciente.html',
        {
            'perfil': perfil,
            'consultas': consultas
        }
    )


@login_required
def agendar_consulta(request):
    perfil = get_object_or_404(
        Perfil,
        usuario=request.user
    )

    if request.method == 'POST':
        form = AgendamentoForm(request.POST)

        if form.is_valid():
            consulta = form.save(commit=False)
            consulta.paciente = perfil
            consulta.save()

            messages.success(
                request,
                'Consulta agendada com sucesso!'
            )

            return redirect('area_paciente')

    else:
        form = AgendamentoForm()

    return render(
        request,
        'tarefas/agendar_consulta.html',
        {'form': form}
    )


@login_required
def cancelar_consulta(request, consulta_id):
    perfil = get_object_or_404(
        Perfil,
        usuario=request.user
    )

    consulta = get_object_or_404(
        Consulta,
        id=consulta_id,
        paciente=perfil
    )

    if request.method == 'POST':

        if consulta.status == 'A':
            consulta.status = 'C'
            consulta.save(update_fields=['status'])

            messages.success(
                request,
                'Consulta cancelada com sucesso!'
            )

        return redirect('area_paciente')

    return redirect('area_paciente')
