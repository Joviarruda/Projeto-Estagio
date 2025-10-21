"""
apps.py - Configuração do aplicativo 'usuarios'.

Define a configuração principal do app, incluindo o nome e o tipo de campo padrão para chaves primárias.
"""

from django.apps import AppConfig

class UsuariosConfig(AppConfig):
    """
    Configuração da aplicação 'usuarios'.
    """
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'usuarios'
