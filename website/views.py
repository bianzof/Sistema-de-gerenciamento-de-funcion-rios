from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required

from .models import Funcionario
from .forms import InsereFuncionarioForm

@login_required
def index(request):
    return render(request, 'website/index.html')

@login_required
def lista_funcionarios(request):
    funcionarios = Funcionario.objects.all()

    context = {
        'funcionarios': funcionarios
    }

    return render(request, 'website/lista_funcionarios.html', context)

@login_required
def cadastra_funcionario(request):
    if request.method == 'POST':
        form = InsereFuncionarioForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('website:lista_funcionarios')
    else:
        form = InsereFuncionarioForm()

    return render(
        request,
        'website/cria_funcionario.html',
        {'form': form}
    )

@login_required
def atualiza_funcionario(request, pk):
    funcionario = get_object_or_404(Funcionario, pk=pk)

    if request.method == 'POST':
        form = InsereFuncionarioForm(request.POST, instance=funcionario)

        if form.is_valid():
            form.save()
            return redirect('website:lista_funcionarios')
    else:
        form = InsereFuncionarioForm(instance=funcionario)

    context = {
        'form': form,
        'funcionario': funcionario
    }

    return render(request, 'website/cria_funcionario.html', context)

@login_required
def excluir_funcionario(request, pk):
    funcionario = get_object_or_404(Funcionario, pk=pk)

    if request.method == 'POST':
        funcionario.delete()
        return redirect('website:lista_funcionarios')

    context = {
        'funcionario': funcionario
    }

    return render(request, 'website/excluir_funcionario.html', context)
