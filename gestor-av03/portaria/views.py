from django.contrib.auth.mixins import LoginRequiredMixin
from django.core.exceptions import ValidationError
from django.db import IntegrityError
from django.shortcuts import get_object_or_404, redirect, render
from django.views import View

from .forms import AlunoForm, HistoricoForm, UsuarioForm
from .models import Aluno, Usuario
from .services import CadastroService, HistoricoService


class InicioView(LoginRequiredMixin, View):
    def get(self, request):
        return render(request, "portaria/inicio.html")


class CadastroView(LoginRequiredMixin, View):
    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            CadastroService.exigir_administrador(request.user)
        return super().dispatch(request, *args, **kwargs)

    def objeto(self, pk):
        return get_object_or_404(self.modelo, pk=pk) if pk is not None else None

    def get(self, request, pk=None):
        return self.exibir(request, self.formulario(instance=self.objeto(pk)))

    def post(self, request, pk=None):
        objeto = self.objeto(pk)
        formulario = self.formulario(request.POST, instance=objeto)
        if formulario.is_valid():
            try:
                self.salvar(request.user, formulario.cleaned_data, objeto)
            except ValidationError as erro:
                formulario.add_error(None, ValidationError(erro.messages))
            except IntegrityError:
                formulario.add_error(None, "O cadastro entra em conflito com um registro existente.")
            else:
                return redirect(self.rota)
        return self.exibir(request, formulario)

    def exibir(self, request, formulario):
        return render(request, "portaria/cadastro.html", {
            "titulo": self.titulo, "form": formulario, "rota": self.rota,
            "registros": self.modelo.objects.order_by("nome"),
        })


class AlunosView(CadastroView):
    modelo = Aluno
    formulario = AlunoForm
    salvar = CadastroService.salvar_aluno
    titulo = "Alunos"
    rota = "alunos"


class UsuariosView(CadastroView):
    modelo = Usuario
    formulario = UsuarioForm
    salvar = CadastroService.salvar_usuario
    titulo = "Usuários"
    rota = "usuarios"


class HistoricoView(LoginRequiredMixin, View):
    def get(self, request):
        formulario = HistoricoForm(request.GET)
        registros = HistoricoService().consultar(request.user, formulario.cleaned_data) if formulario.is_valid() else []
        return render(request, "portaria/historico.html", {"form": formulario, "registros": registros})
