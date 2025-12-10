from django.db import models

# Create your models here.


class Usuario(models.Model):
    TIPO_CHOICES = [
        ("PF", "Pessoa Física"),
        ("ONG", "Centro de Adoção / ONG"),
    ]

    tipo = models.CharField(max_length=10, choices=TIPO_CHOICES)
    nome = models.CharField(max_length=150)
    email = models.EmailField(unique=True)
    telefone = models.CharField(max_length=30)
    localizacao = models.CharField(max_length=150)
    senha = models.CharField(max_length=128)  

    criado_em = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nome
    
    from django.db import models

# opção Sim/Não que você pode reaproveitar em vários campos
SIM_NAO_CHOICES = (
    ("Sim", "Sim"),
    ("Não", "Não"),
)


class Pet(models.Model):
    # Informações da organização (agora opcionais, já que saíram do formulário)
    nome_org = models.CharField(
        "Nome da organização",
        max_length=150,
        blank=True
    )
    contato_org = models.CharField(
        "Contato",
        max_length=50,
        blank=True
    )
    endereco_org = models.CharField(
        "Endereço",
        max_length=200,
        blank=True
    )
    # criar uma foreign key para o usuario (futuro)

    # Informações do pet
    nome_pet = models.CharField("Nome do pet", max_length=100)
    raca = models.CharField("Raça", max_length=100)
    idade = models.CharField("Idade", max_length=20)   # Filhote / Adulto / Idoso
    porte = models.CharField("Porte", max_length=20)   # Pequeno / Médio / Grande
    sexo = models.CharField("Sexo", max_length=10)     # Macho / Fêmea

    vacinado = models.CharField(
        "Vacinado",
        max_length=3,
        choices=SIM_NAO_CHOICES
    )  # Sim / Não

    castrado = models.CharField(
        "Castrado",
        max_length=3,
        choices=SIM_NAO_CHOICES
    )  # Sim / Não

    # 👉 NOVO CAMPO
    vermifugado = models.CharField(
        "Vermifugado",
        max_length=3,
        choices=SIM_NAO_CHOICES,
        blank=True,    # deixa opcional
    )

    temperamento = models.TextField("Temperamento", blank=True)
    descricao = models.TextField("Descrição", blank=True)

    foto = models.ImageField("Foto principal", upload_to="pets/")

    criado_em = models.DateTimeField("Criado em", auto_now_add=True)

    def __str__(self):
        return self.nome_pet


class PetFoto(models.Model):
    pet = models.ForeignKey(
        Pet,
        related_name="fotos_extra",
        on_delete=models.CASCADE
    )
    imagem = models.ImageField("Foto", upload_to="pets/")
    criado_em = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Foto de {self.pet.nome_pet}"

from django.db import models
from django.contrib.auth.models import User

class CentroAdocao(models.Model):
    usuario = models.OneToOneField(User, on_delete=models.CASCADE)
    nome = models.CharField(max_length=100)
    endereco = models.CharField(max_length=200, blank=True)
    telefone = models.CharField(max_length=15, blank=True)

    def __str__(self):
        return self.nome


class Pet(models.Model):
    centro = models.ForeignKey(CentroAdocao, on_delete=models.CASCADE, related_name="pets")
    nome = models.CharField(max_length=100)
    especie = models.CharField(max_length=50)
    idade = models.CharField(max_length=30)
    descricao = models.TextField(blank=True)

    def __str__(self):
        return self.nome


class Mensagem(models.Model):
    pet = models.ForeignKey(Pet, on_delete=models.CASCADE, related_name="mensagens")
    nome_interessado = models.CharField(max_length=100)
    email_interessado = models.EmailField()
    mensagem = models.TextField()
    data = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Interesse em {self.pet.nome}"


