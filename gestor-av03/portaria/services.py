from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import PermissionDenied
from django.db import transaction
from django.db.models import Q

from .models import Aluno, Movimentacao, Usuario


class CadastroService:
    @staticmethod
    def exigir_administrador(autor):
        if not (autor.is_authenticated and autor.is_active and autor.perfil == Usuario.Perfil.ADMINISTRADOR):
            raise PermissionDenied

    @classmethod
    @transaction.atomic
    def salvar_aluno(cls, autor, dados, aluno=None):
        cls.exigir_administrador(autor)
        aluno = aluno or Aluno()
        for campo in ("matricula", "nome", "curso_serie", "turma", "turno", "ativo"):
            setattr(aluno, campo, dados[campo])
        aluno.full_clean()
        aluno.save()
        return aluno

    @classmethod
    @transaction.atomic
    def salvar_usuario(cls, autor, dados, usuario=None):
        cls.exigir_administrador(autor)
        novo = usuario is None
        usuario = usuario or Usuario()
        usuario.nome = dados["nome"]
        usuario.email = dados["email"].strip().lower()
        usuario.perfil = dados["perfil"]
        usuario.is_active = dados["is_active"]
        senha = dados.get("nova_senha")
        if novo or senha:
            validate_password(senha or "", usuario)
            usuario.set_password(senha)
        usuario.full_clean()
        usuario.save()
        return usuario


class HistoricoService:
    def consultar(self, autor, filtros):
        if not (autor.is_authenticated and autor.is_active):
            raise PermissionDenied
        consulta = Movimentacao.objects.select_related("aluno")
        termo = filtros.get("busca")
        if termo:
            consulta = consulta.filter(Q(aluno__nome__icontains=termo) | Q(aluno__matricula__icontains=termo))
        for campo, lookup in {
            "inicio": "data_hora__date__gte", "fim": "data_hora__date__lte",
            "sentido": "sentido", "resultado": "resultado",
        }.items():
            if filtros.get(campo):
                consulta = consulta.filter(**{lookup: filtros[campo]})
        return consulta
