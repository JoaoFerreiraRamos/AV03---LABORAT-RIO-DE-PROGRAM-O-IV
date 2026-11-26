import uuid

from django.contrib.auth.base_user import BaseUserManager
from django.contrib.auth.models import AbstractUser
from django.db import models
from django.db.models.functions import Lower


class UsuarioManager(BaseUserManager):
    use_in_migrations = True

    def create_user(self, email, password=None, **campos):
        usuario = self.model(email=email.strip().lower(), **campos)
        usuario.set_password(password)
        usuario.save(using=self._db)
        return usuario

    def create_superuser(self, email, password=None, **campos):
        campos.update(is_staff=True, is_superuser=True, perfil="administrador")
        return self.create_user(email, password, **campos)

    def get_by_natural_key(self, email):
        return self.get(email=email.strip().lower())


class Usuario(AbstractUser):
    class Perfil(models.TextChoices):
        ADMINISTRADOR = "administrador", "Administrador"
        OPERADOR = "operador", "Operador"

    username = None
    first_name = None
    last_name = None
    email = models.EmailField(max_length=120, unique=True)
    nome = models.CharField(max_length=120)
    perfil = models.CharField(max_length=13, choices=Perfil, default=Perfil.OPERADOR)
    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["nome"]
    objects = UsuarioManager()

    class Meta:
        constraints = [models.UniqueConstraint(Lower("email"), name="usuario_email_sem_distincao_de_caixa")]


class Aluno(models.Model):
    class Turno(models.TextChoices):
        MANHA = "manha", "Manhã"
        TARDE = "tarde", "Tarde"
        NOITE = "noite", "Noite"

    matricula = models.CharField(max_length=10, unique=True)
    nome = models.CharField(max_length=120)
    curso_serie = models.CharField(max_length=80, verbose_name="curso ou série")
    turma = models.CharField(max_length=10)
    turno = models.CharField(max_length=5, choices=Turno)
    ativo = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.matricula} · {self.nome}"


class Movimentacao(models.Model):
    class Sentido(models.TextChoices):
        ENTRADA = "entrada", "Entrada"
        SAIDA = "saida", "Saída"

    class Resultado(models.TextChoices):
        CONFIRMADA = "confirmada", "Passagem confirmada"
        SEM_PASSAGEM = "sem_passagem", "Autorizada sem passagem"
        NEGADA = "negada", "Negada"
        FALHA = "falha", "Falha"

    tentativa = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)
    aluno = models.ForeignKey(Aluno, null=True, on_delete=models.PROTECT)
    operador = models.ForeignKey(Usuario, on_delete=models.PROTECT)
    data_hora = models.DateTimeField(auto_now_add=True, db_index=True)
    sentido = models.CharField(max_length=7, choices=Sentido)
    resultado = models.CharField(max_length=12, choices=Resultado)
    motivo = models.CharField(max_length=300, blank=True)

    class Meta:
        ordering = ["-data_hora", "-pk"]
