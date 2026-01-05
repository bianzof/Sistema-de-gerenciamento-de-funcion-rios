from django.urls import path
from . import views

app_name = 'website'

urlpatterns = [
    path('', views.index, name='index'),
    path('funcionarios/', views.lista_funcionarios, name='lista_funcionarios'),
    path('cadastrar/', views.cadastra_funcionario, name='cadastra_funcionario'),
    path('editar/<int:pk>/', views.atualiza_funcionario, name='atualiza_funcionario'),
    path('excluir/<int:pk>/', views.excluir_funcionario, name='deleta_funcionario'),
]
