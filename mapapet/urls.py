from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from core import views

urlpatterns = [
    path('admin/', admin.site.urls),
    # Páginas públicas
    path('', views.pagina_inicial, name='pagina_inicial'),
    path('sobre/', views.sobre, name='sobre'),
    path('ajuda/', views.ajuda, name='ajuda'),
    path('contato/', views.contato, name='contato'),
    
    # Autenticação
    path('cadastro/', views.cadastro, name='cadastro'),
    path('cadastro/sucesso/', views.cadastro_sucesso, name='cadastro_sucesso'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    
    # Área do usuário logado
    path('conta/', views.conta_logada, name='conta_logada'),
    path('meus-pets/', views.meus_pets, name='meus_pets'),
    path('mensagens/', views.mensagens, name='mensagens'),
    
    # Pets
    path('pet/cadastrar/', views.cadastrar_pet, name='cadastrar_pet'),
    path('pet/<int:pet_id>/', views.perfil_pet, name='perfil_pet'),
    path('pet/<int:pet_id>/deletar/', views.deletar_pet, name='deletar_pet'),
    
    # Páginas informativas
    path('alimentacao/', views.alimentacao, name='alimentacao'),
    path('rotina/', views.rotina, name='rotina'),
]

# Servir arquivos de mídia em desenvolvimento
# Nota: Arquivos estáticos são servidos automaticamente pelo django.contrib.staticfiles
# quando DEBUG=True e o servidor é iniciado com 'python manage.py runserver'
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)