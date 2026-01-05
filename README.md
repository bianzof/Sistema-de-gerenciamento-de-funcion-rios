# Sistema de Gerenciamento de Funcionários

Projeto Django simples para gerenciar cadastro, edição e exclusão de funcionários.

## Visão geral
- Aplicação: Django (configurado para SQLite por padrão)
- Estrutura: templates em `website/templates`, app `website`
- Funcionalidades: listar, criar, atualizar e excluir funcionários; autenticação via `django.contrib.auth`.

## Pré-requisitos
- Python 3.10+ (ou versão compatível)
- Virtual environment (recomendado)

## Instalação rápida
1. Crie e ative um ambiente virtual:

```bash
python -m venv venv
# Windows PowerShell
venv\Scripts\Activate.ps1
# Windows cmd
venv\Scripts\activate.bat
# macOS / Linux
source venv/bin/activate
```

2. Instale dependências (adapte se houver `requirements.txt`):

```bash
pip install -r requirements.txt
# ou, se não existir requirements.txt, instale Django e widget-tweaks
pip install django django-widget-tweaks
```

3. Aplique migrations e crie superusuário:

```bash
python manage.py migrate
python manage.py createsuperuser
```

4. Rode o servidor de desenvolvimento:

```bash
python manage.py runserver
```

Acesse: http://127.0.0.1:8000/

## Principais arquivos e pontos de interesse
- `website/models.py` — modelo `Funcionario`.
- `website/views.py` — views baseadas em classes (List/Create/Update/Delete).
- `website/urls.py` — rotas da aplicação (namespace `website`).
- `website/templates/website/` — templates: `cria_funcionario.html`, `lista_funcionarios.html`, `excluir_funcionario.html`, `atualiza_funcionários` e `_layouts/base.html`.
- `config/settings.py` — configurações do projeto (DB, STATICFILES_DIRS, etc.).

## Notas sobre templates e rota
- Alguns nomes de rota/URL podem variar (`adiciona_funcionario`, `cadastra_funcionario`, `lista_funcionarios` etc.). Se ocorrerem erros de `NoReverseMatch`, verifique `website/urls.py` e os `name=` usados nos templates.
- Há uso de `django-widget-tweaks` nos templates para aplicar classes aos campos de formulário.

## Testes
Se houver testes implementados:

```bash
python manage.py test
```

## Acessibilidade e estilo
- Os templates foram ajustados para melhor indentação e inclusão de atributos úteis (ex.: `type="submit"`, `aria-label` em botões onde aplicável).
- Verifique `website/static/website/css/master.css` e `website/css/bootstrap.min.css` (em `static/`) para alterações visuais.

## Próximos passos sugeridos
- Padronizar nomes das rotas (usar um padrão único: `adiciona_`, `atualiza_`, `deleta_` ou `cadastra_`).
- Adicionar `requirements.txt` com versões fixas.
- Cobertura de testes básicos para CRUD.
