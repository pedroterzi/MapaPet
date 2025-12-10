from django.contrib import admin

# Register your models here.


from .models import Pet, PetFoto


class PetFotoInline(admin.TabularInline):  # ou StackedInline
    model = PetFoto
    extra = 0


@admin.register(Pet)
class PetAdmin(admin.ModelAdmin):
    list_display = ("nome_pet", "raca", "idade", "porte", "sexo")
    search_fields = ("nome_pet", "raca", "nome_org")
    list_filter = ("porte", "sexo", "vacinado", "castrado")
    inlines = [PetFotoInline]


@admin.register(PetFoto)
class PetFotoAdmin(admin.ModelAdmin):
    list_display = ("pet", "imagem", "criado_em")

from django.contrib import admin
from .models import CentroAdocao, Pet, Mensagem

@admin.register(CentroAdocao)
class CentroAdocaoAdmin(admin.ModelAdmin):
    list_display = ("id", "nome", "telefone", "endereco", "usuario")
    search_fields = ("nome", "usuario__username")


@admin.register(Pet)
class PetAdmin(admin.ModelAdmin):
    list_display = ("id", "nome", "especie", "idade", "centro")
    search_fields = ("nome", "especie")
    list_filter = ("especie", "centro")


@admin.register(Mensagem)
class MensagemAdmin(admin.ModelAdmin):
    list_display = ("id", "pet", "nome_interessado", "email_interessado", "data")
    search_fields = ("nome_interessado", "email_interessado", "pet__nome")
    list_filter = ("data", "pet")