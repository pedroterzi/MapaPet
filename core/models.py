from django.db import models
from django.contrib.auth.models import AbstractUser

class Usuario(AbstractUser):
    TIPO_CHOICES = [
        ('PF', 'Pessoa Física'),
        ('ONG', 'Centro de Adoção / ONG'),
    ]
    
    tipo = models.CharField(max_length=3, choices=TIPO_CHOICES, default='PF')
    telefone = models.CharField(max_length=20, default='')
    localizacao = models.CharField(max_length=200, default='')

    email = models.EmailField(unique=True)  # OBRIGATÓRIO para login por email

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']  # Django exige isso

    groups = models.ManyToManyField(
        'auth.Group',
        related_name='mapapet_usuarios',
        blank=True
    )
    user_permissions = models.ManyToManyField(
        'auth.Permission',
        related_name='mapapet_usuarios',
        blank=True
    )

    class Meta:
        verbose_name = 'Usuário'
        verbose_name_plural = 'Usuários'

    def __str__(self):
        return f"{self.first_name} ({self.get_tipo_display()})"



class Pet(models.Model):
    IDADE_CHOICES = [
        ('Filhote', 'Filhote'),
        ('Adulto', 'Adulto'),
        ('Idoso', 'Idoso'),
    ]
    
    PORTE_CHOICES = [
        ('Pequeno', 'Pequeno'),
        ('Médio', 'Médio'),
        ('Grande', 'Grande'),
    ]
    
    SEXO_CHOICES = [
        ('Macho', 'Macho'),
        ('Fêmea', 'Fêmea'),
    ]
    
    SIM_NAO_CHOICES = [
        ('Sim', 'Sim'),
        ('Não', 'Não'),
    ]
    
    ESTADOS_BRASIL = [
        ('', 'Selecione o estado'),
        ('AC', 'Acre'),
        ('AL', 'Alagoas'),
        ('AP', 'Amapá'),
        ('AM', 'Amazonas'),
        ('BA', 'Bahia'),
        ('CE', 'Ceará'),
        ('DF', 'Distrito Federal'),
        ('ES', 'Espírito Santo'),
        ('GO', 'Goiás'),
        ('MA', 'Maranhão'),
        ('MT', 'Mato Grosso'),
        ('MS', 'Mato Grosso do Sul'),
        ('MG', 'Minas Gerais'),
        ('PA', 'Pará'),
        ('PB', 'Paraíba'),
        ('PR', 'Paraná'),
        ('PE', 'Pernambuco'),
        ('PI', 'Piauí'),
        ('RJ', 'Rio de Janeiro'),
        ('RN', 'Rio Grande do Norte'),
        ('RS', 'Rio Grande do Sul'),
        ('RO', 'Rondônia'),
        ('RR', 'Roraima'),
        ('SC', 'Santa Catarina'),
        ('SP', 'São Paulo'),
        ('SE', 'Sergipe'),
        ('TO', 'Tocantins'),
    ]
    
    # Relacionamento com usuário
    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE, related_name='pets')
    
    # Informações básicas
    nome_pet = models.CharField(max_length=100, verbose_name='Nome do Pet')
    raca = models.CharField(max_length=100, verbose_name='Raça')
    idade = models.CharField(max_length=20, choices=IDADE_CHOICES)
    porte = models.CharField(max_length=20, choices=PORTE_CHOICES)
    sexo = models.CharField(max_length=10, choices=SEXO_CHOICES)
    
    # Saúde
    vacinado = models.CharField(max_length=3, choices=SIM_NAO_CHOICES)
    castrado = models.CharField(max_length=3, choices=SIM_NAO_CHOICES)
    vermifugado = models.CharField(max_length=3, choices=SIM_NAO_CHOICES)
    
    # Localização
    localizacao = models.CharField(max_length=2, choices=ESTADOS_BRASIL, blank=True, null=True, verbose_name='Estado')
    
    # Descrição
    temperamento = models.TextField(blank=True, null=True)
    descricao = models.TextField(blank=True, null=True, verbose_name='Descrição')
    
    # Dados administrativos
    data_cadastro = models.DateTimeField(auto_now_add=True)
    disponivel = models.BooleanField(default=True)
    
    class Meta:
        verbose_name = 'Pet'
        verbose_name_plural = 'Pets'
        ordering = ['-data_cadastro']
    
    def __str__(self):
        return f"{self.nome_pet} - {self.raca}"


class FotoPet(models.Model):
    pet = models.ForeignKey(Pet, on_delete=models.CASCADE, related_name='fotos')
    imagem = models.ImageField(upload_to='pets/%Y/%m/')
    principal = models.BooleanField(default=False)
    data_upload = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'Foto do Pet'
        verbose_name_plural = 'Fotos dos Pets'
        ordering = ['-principal', '-data_upload']
    
    def __str__(self):
        return f"Foto de {self.pet.nome_pet}"


class Mensagem(models.Model):
    # Pet relacionado
    pet = models.ForeignKey(Pet, on_delete=models.CASCADE, related_name='mensagens')
    
    # Dados do interessado
    nome_interessado = models.CharField(max_length=200)
    email_interessado = models.EmailField()
    telefone_interessado = models.CharField(max_length=20, blank=True, null=True)
    
    # Mensagem
    mensagem = models.TextField()
    
    # Controle
    data = models.DateTimeField(auto_now_add=True)
    lida = models.BooleanField(default=False)
    
    class Meta:
        verbose_name = 'Mensagem'
        verbose_name_plural = 'Mensagens'
        ordering = ['-data']
    
    def __str__(self):
        return f"Interesse de {self.nome_interessado} em {self.pet.nome_pet}"


class TextoInformativo(models.Model):
    SECAO_CHOICES = [
        ('alimentacao', 'Alimentação'),
        ('rotina', 'Rotina'),
        ('saude', 'Saúde'),
    ]
    
    secao = models.CharField(max_length=50, choices=SECAO_CHOICES, unique=True)
    conteudo = models.TextField()
    data_atualizacao = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Texto Informativo'
        verbose_name_plural = 'Textos Informativos'
    
    def __str__(self):
        return f"Texto: {self.get_secao_display()}"