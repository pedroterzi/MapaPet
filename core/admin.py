from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Usuario, Pet, FotoPet, Mensagem, TextoInformativo


@admin.register(Usuario)
class UsuarioAdmin(UserAdmin):
    list_display = ['username', 'first_name', 'email', 'tipo', 'localizacao', 'is_active']
    list_filter = ['tipo', 'is_active', 'date_joined']
    search_fields = ['username', 'first_name', 'email', 'localizacao']
    
    fieldsets = UserAdmin.fieldsets + (
        ('Informações MapaPet', {
            'fields': ('tipo', 'telefone', 'localizacao')
        }),
    )
    
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Informações MapaPet', {
            'fields': ('tipo', 'telefone', 'localizacao', 'first_name', 'email')
        }),
    )


class FotoPetInline(admin.TabularInline):
    model = FotoPet
    extra = 1
    fields = ['imagem', 'principal']


@admin.register(Pet)
class PetAdmin(admin.ModelAdmin):
    list_display = ['nome_pet', 'raca', 'idade', 'porte', 'sexo', 'usuario', 'disponivel', 'data_cadastro']
    list_filter = ['disponivel', 'idade', 'porte', 'sexo', 'vacinado', 'castrado', 'data_cadastro']
    search_fields = ['nome_pet', 'raca', 'usuario__first_name', 'temperamento']
    date_hierarchy = 'data_cadastro'
    readonly_fields = ['data_cadastro']
    
    fieldsets = [
        ('Usuário', {
            'fields': ['usuario']
        }),
        ('Informações Básicas', {
            'fields': ['nome_pet', 'raca', 'idade', 'porte', 'sexo']
        }),
        ('Saúde', {
            'fields': ['vacinado', 'castrado', 'vermifugado']
        }),
        ('Descrição', {
            'fields': ['temperamento', 'descricao']
        }),
        ('Status', {
            'fields': ['disponivel', 'data_cadastro']
        }),
    ]
    
    inlines = [FotoPetInline]
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('usuario')


@admin.register(FotoPet)
class FotoPetAdmin(admin.ModelAdmin):
    list_display = ['pet', 'principal', 'data_upload', 'thumbnail']
    list_filter = ['principal', 'data_upload']
    search_fields = ['pet__nome_pet']
    readonly_fields = ['data_upload', 'preview']
    
    def thumbnail(self, obj):
        if obj.imagem:
            return f'<img src="{obj.imagem.url}" width="50" height="50" style="object-fit: cover; border-radius: 4px;" />'
        return '-'
    thumbnail.short_description = 'Miniatura'
    thumbnail.allow_tags = True
    
    def preview(self, obj):
        if obj.imagem:
            return f'<img src="{obj.imagem.url}" style="max-width: 300px; max-height: 300px;" />'
        return '-'
    preview.short_description = 'Preview'
    preview.allow_tags = True


@admin.register(Mensagem)
class MensagemAdmin(admin.ModelAdmin):
    list_display = ['pet', 'nome_interessado', 'email_interessado', 'data', 'lida']
    list_filter = ['lida', 'data']
    search_fields = ['nome_interessado', 'email_interessado', 'pet__nome_pet']
    date_hierarchy = 'data'
    readonly_fields = ['data']
    
    fieldsets = [
        ('Pet', {
            'fields': ['pet']
        }),
        ('Interessado', {
            'fields': ['nome_interessado', 'email_interessado', 'telefone_interessado']
        }),
        ('Mensagem', {
            'fields': ['mensagem']
        }),
        ('Controle', {
            'fields': ['lida', 'data']
        }),
    ]
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('pet', 'pet__usuario')
    
    actions = ['marcar_como_lida', 'marcar_como_nao_lida']
    
    def marcar_como_lida(self, request, queryset):
        count = queryset.update(lida=True)
        self.message_user(request, f'{count} mensagem(ns) marcada(s) como lida(s).')
    marcar_como_lida.short_description = 'Marcar como lida'
    
    def marcar_como_nao_lida(self, request, queryset):
        count = queryset.update(lida=False)
        self.message_user(request, f'{count} mensagem(ns) marcada(s) como não lida(s).')
    marcar_como_nao_lida.short_description = 'Marcar como não lida'


@admin.register(TextoInformativo)
class TextoInformativoAdmin(admin.ModelAdmin):
    list_display = ['secao', 'data_atualizacao']
    list_filter = ['secao']
    readonly_fields = ['data_atualizacao']
    
    fieldsets = [
        ('Seção', {
            'fields': ['secao']
        }),
        ('Conteúdo', {
            'fields': ['conteudo']
        }),
        ('Atualização', {
            'fields': ['data_atualizacao']
        }),
    ]