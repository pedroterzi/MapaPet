"""
URL configuration for mapapet project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from . import views
from django.urls import path, include


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', login_view, name='login'),
    path('cadastro/', cadastro_view, name='cadastro'), 
    path('cadastro/sucesso/', cadastro_sucesso, name='cadastro_sucesso'),  
    path('login/', login_view, name='login'),
    path("cadastro/", views.cadastro_pet, name="cadastro_pet"),
    path('', include('appmapapet.urls')),  # /cadastro/ vai cair na view
    path("", views.conta_logada, name="conta_logada"),
    path("painel/", views.painel, name="painel"),
    path("pets/", views.lista_pets, name="lista_pets"),
    path("pets/adicionar/", views.adicionar_pet, name="adicionar_pet"),
    path("meus-pets/", views.meus_pets, name="meus_pets"),
    path("adicionar-pet/", views.adicionar_pet, name="adicionar_pet"),
    path("mensagens/", views.mensagens, name="mensagens"),
    path('admin/', admin.site.urls),
    path('', include('conta.urls')),
    path('admin/', admin.site.urls),
    path("", main_page, name = 'main_page'),
    path('alimentacao/', alimentacao),
    path('rotina/', rotina),
    path('animal/add', animal_form),
    path('animal/edit/<int:id>', animal_update_form),
    path('usuario/novo/', usuario_form, name='usuario_form')

]
