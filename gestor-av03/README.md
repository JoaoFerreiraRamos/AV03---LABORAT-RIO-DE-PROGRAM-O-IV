# GESTOR — AV03

Fundação do sistema de portaria escolar. Consulte o [PRD](prd.md), a [arquitetura](docs/arquitetura.md), o [ADR](docs/adr/001-django-mvt-service.md) e as [specs](docs/specs/001-fundacao.md).

## Executar localmente

Na pasta do projeto, com Python 3.10 ou superior:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Abra http://127.0.0.1:8000/ e entre com o e-mail criado. As migrations são o histórico executável do banco pelo ORM. O arquivo `banco.sql` contém o esquema SQLite correspondente.

A fundação oferece login, logout, cadastros de alunos e usuários com edição e status, e histórico com filtros. A integração da câmera, do controlador da catraca e o fluxo de saída antecipada estão previstos na [spec de portaria](docs/specs/002-portaria.md). O histórico começa vazio.
