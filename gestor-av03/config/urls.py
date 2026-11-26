from django.contrib.auth import views as auth_views
from django.urls import path

from portaria.views import AlunosView, HistoricoView, InicioView, UsuariosView

urlpatterns = [
    path("", InicioView.as_view(), name="inicio"),
    path("login/", auth_views.LoginView.as_view(), name="login"),
    path("sair/", auth_views.LogoutView.as_view(), name="logout"),
    path("alunos/", AlunosView.as_view(), name="alunos"),
    path("alunos/<int:pk>/", AlunosView.as_view(), name="editar_alunos"),
    path("usuarios/", UsuariosView.as_view(), name="usuarios"),
    path("usuarios/<int:pk>/", UsuariosView.as_view(), name="editar_usuarios"),
    path("historico/", HistoricoView.as_view(), name="historico"),
]
