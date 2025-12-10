from django.apps import AppConfig


class CoreConfig(AppConfig):
    name = 'core'

class CadastroConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'cadastro'


class LoginConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'login'

class AppmapapetConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'appmapapet'

class ContaConfig(AppConfig):
    name = 'conta'
