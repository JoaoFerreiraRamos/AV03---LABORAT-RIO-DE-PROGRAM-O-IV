from django import forms

from .models import Aluno, Movimentacao, Usuario


class AlunoForm(forms.ModelForm):
    class Meta:
        model = Aluno
        fields = ["matricula", "nome", "curso_serie", "turma", "turno", "ativo"]


class UsuarioForm(forms.ModelForm):
    nova_senha = forms.CharField(required=False, label="Senha", widget=forms.PasswordInput)

    class Meta:
        model = Usuario
        fields = ["nome", "email", "perfil", "is_active"]

    def clean_email(self):
        return self.cleaned_data["email"].lower()

    def clean_nova_senha(self):
        senha = self.cleaned_data["nova_senha"]
        if self.instance._state.adding and not senha:
            raise forms.ValidationError("Informe a senha do novo usuário.")
        return senha


class HistoricoForm(forms.Form):
    busca = forms.CharField(required=False, label="Nome ou matrícula")
    inicio = forms.DateField(required=False, widget=forms.DateInput(attrs={"type": "date"}))
    fim = forms.DateField(required=False, widget=forms.DateInput(attrs={"type": "date"}))
    sentido = forms.ChoiceField(required=False, choices=[("", "Todos"), *Movimentacao.Sentido.choices])
    resultado = forms.ChoiceField(required=False, choices=[("", "Todos"), *Movimentacao.Resultado.choices])

    def clean(self):
        dados = super().clean()
        if dados.get("inicio") and dados.get("fim") and dados["inicio"] > dados["fim"]:
            self.add_error("fim", "A data final deve ser igual ou posterior à inicial.")
        return dados
