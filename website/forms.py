from django import forms
from .models import Funcionario

class InsereFuncionarioForm(forms.ModelForm):
    class Meta:
        model = Funcionario
        fields = ['nome', 'sobrenome', 'tempo_de_servico','cpf', 'remuneracao']

