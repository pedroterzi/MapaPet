from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import Usuario, Pet, Mensagem

class CadastroUsuarioForm(UserCreationForm):
    nome = forms.CharField(
        max_length=200,
        widget=forms.TextInput(attrs={
            'placeholder': 'Seu nome ou nome da ONG'
        })
    )
    
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={
            'placeholder': 'seuemail@exemplo.com'
        })
    )
    
    telefone = forms.CharField(
        max_length=20,
        widget=forms.TextInput(attrs={
            'placeholder': '(21) 99999-9999'
        })
    )
    
    localizacao = forms.CharField(
        max_length=200,
        widget=forms.TextInput(attrs={
            'placeholder': 'Bairro, Cidade - UF'
        })
    )
    
    tipo = forms.ChoiceField(
        choices=[('', 'Selecione')] + Usuario.TIPO_CHOICES,
        widget=forms.Select()
    )
    
    termos = forms.BooleanField(
        required=True,
        error_messages={'required': 'Você precisa concordar com os termos de uso'}
    )
    
    password1 = forms.CharField(
        label='Senha',
        widget=forms.PasswordInput(attrs={
            'placeholder': 'Crie uma senha'
        })
    )
    
    password2 = forms.CharField(
        label='Confirmar senha',
        widget=forms.PasswordInput(attrs={
            'placeholder': 'Repita a senha'
        })
    )
    
    class Meta:
        model = Usuario
        fields = ['tipo', 'nome', 'email', 'telefone', 'localizacao', 'password1', 'password2']
    
    def clean_email(self):
        email = self.cleaned_data.get('email')
        if email:
            # Verificar se já existe um usuário com este email (como username ou email)
            if Usuario.objects.filter(username=email).exists() or Usuario.objects.filter(email=email).exists():
                raise forms.ValidationError('Este e-mail já está cadastrado. Por favor, use outro e-mail ou faça login.')
        return email
    
    def save(self, commit=True):
        user = super().save(commit=False)
        user.username = self.cleaned_data['email']
        user.first_name = self.cleaned_data['nome']
        user.email = self.cleaned_data['email']
        user.telefone = self.cleaned_data['telefone']
        user.localizacao = self.cleaned_data['localizacao']
        user.tipo = self.cleaned_data['tipo']
        
        if commit:
            user.save()
        return user


class LoginForm(forms.Form):
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'id': 'email',
            'placeholder': 'Digite seu e-mail',
        })
    )

    senha = forms.CharField(
        strip=False,
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'id': 'senha',
            'placeholder': 'Digite sua senha',
        })
    )

    def clean_email(self):
        email = self.cleaned_data.get('email')
        return email.lower()


class CadastroPetForm(forms.ModelForm):
    fotos = forms.FileField(
        required=False,
        widget=forms.ClearableFileInput(attrs={
            'accept': 'image/*'
        }),
        label='Foto do Pet'
    )
    
    class Meta:
        model = Pet
        fields = [
            'nome_pet', 'raca', 'idade', 'porte', 'sexo',
            'vacinado', 'castrado', 'vermifugado',
            'temperamento', 'descricao', 'localizacao'
        ]
        
        widgets = {
            'nome_pet': forms.TextInput(attrs={
                'placeholder': 'Ex: Rex, Bella, Thor...'
            }),
            'raca': forms.TextInput(attrs={
                'placeholder': 'Ex: Labrador, SRD, Poodle...'
            }),
            'idade': forms.Select(attrs={
                'class': 'select'
            }),
            'porte': forms.Select(attrs={
                'class': 'select'
            }),
            'sexo': forms.Select(attrs={
                'class': 'select'
            }),
            'vacinado': forms.Select(attrs={
                'class': 'select'
            }),
            'castrado': forms.Select(attrs={
                'class': 'select'
            }),
            'vermifugado': forms.Select(attrs={
                'class': 'select'
            }),
            'temperamento': forms.Textarea(attrs={
                'rows': 3,
                'placeholder': 'Ex: dócil, ativo, brincalhão...'
            }),
            'descricao': forms.Textarea(attrs={
                'rows': 4,
                'placeholder': 'Conte mais sobre o pet...'
            }),
            'localizacao': forms.Select(attrs={
                'class': 'select'
            }),
        }


class MensagemForm(forms.ModelForm):
    nome_interessado = forms.CharField(
        max_length=200,
        required=True,
        widget=forms.TextInput(attrs={
            'placeholder': 'Digite seu nome',
            'required': True
        }),
        label='Nome completo'
    )
    
    email_interessado = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={
            'placeholder': 'Digite seu e-mail',
            'required': True
        }),
        label='E-mail'
    )
    
    telefone_interessado = forms.CharField(
        max_length=20,
        required=False,
        widget=forms.TextInput(attrs={
            'placeholder': '(21) 99999-9999'
        }),
        label='Telefone (opcional)'
    )
    
    mensagem = forms.CharField(
        required=True,
        widget=forms.Textarea(attrs={
            'rows': 5,
            'placeholder': 'Digite sua mensagem...',
            'required': True
        }),
        label='Mensagem'
    )
    
    class Meta:
        model = Mensagem
        fields = ['nome_interessado', 'email_interessado', 'telefone_interessado', 'mensagem']


class BuscaPetForm(forms.Form):
    localizacao = forms.ChoiceField(
        required=False,
        choices=[('', 'Todos os estados')] + Pet.ESTADOS_BRASIL[1:],  # Remove a opção vazia duplicada
        widget=forms.Select(attrs={
            'class': 'select'
        })
    )
    
    idade = forms.ChoiceField(
        required=False,
        choices=[('', 'Todas as idades')] + Pet.IDADE_CHOICES
    )
    
    porte = forms.ChoiceField(
        required=False,
        choices=[('', 'Todos os portes')] + Pet.PORTE_CHOICES
    )
    
    sexo = forms.ChoiceField(
        required=False,
        choices=[('', 'Ambos')] + Pet.SEXO_CHOICES
    )