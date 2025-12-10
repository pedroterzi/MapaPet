from django import forms
from .models import Pet


class PetForm(forms.ModelForm):
    class Meta:
        model = Pet
        fields = "__all__"   # inclui vermifugado automaticamente

    # validações de exemplo (agora com os nomes certos)

    def clean_nome_org(self):
        nome = (self.cleaned_data.get("nome_org") or "").strip()
        # só valida se a pessoa preencher algo
        if nome and len(nome) < 3:
            raise forms.ValidationError(
                "O nome da organização deve ter pelo menos 3 caracteres."
            )
        return nome

    def clean_contato_org(self):
        contato = (self.cleaned_data.get("contato_org") or "").strip()
        # aqui deixei opcional: só reclama se você quiser deixar obrigatório
        # if not contato:
        #     raise forms.ValidationError("Informe um telefone de contato.")
        return contato

    def clean_nome_pet(self):
        nome = (self.cleaned_data.get("nome_pet") or "").strip()
        if not nome:
            raise forms.ValidationError("Informe o nome do pet.")
        return nome


class PetForm(forms.ModelForm):
    class Meta:
        model = Pet
        fields = ['nome', 'especie', 'idade', 'descricao']

        from django import forms
from .models import Usuario

class CadastroForm(forms.ModelForm):
    confirmar_senha = forms.CharField(
        widget=forms.PasswordInput(),
        label="Confirmar senha"
    )

    class Meta:
        model = Usuario
        fields = [
            "tipo",
            "nome",
            "email",
            "telefone",
            "localizacao",
            "senha",
        ]
        widgets = {
            "senha": forms.PasswordInput(),
        }
        labels = {
            "tipo": "Tipo de cadastro",
            "nome": "Nome",
            "email": "E-mail",
            "telefone": "Telefone",
            "localizacao": "Localização",
            "senha": "Senha",
        }

    def clean_email(self):
        email = self.cleaned_data.get("email")
        if Usuario.objects.filter(email=email).exists():
            raise forms.ValidationError("Este e-mail já está cadastrado.")
        return email

    def clean(self):
        cleaned_data = super().clean()
        senha = cleaned_data.get("senha")
        confirmar = cleaned_data.get("confirmar_senha")

        if senha != confirmar:
            raise forms.ValidationError("As senhas não coincidem.")

        return cleaned_data

class LoginForm(forms.ModelForm):
    class Meta:
        model = Usuario
        fields = ['email', 'senha']