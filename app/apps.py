"""
apps.py - Configuração da aplicação Django

Define a configuração principal do app, incluindo nome e auto field padrão.
"""

from django.apps import AppConfig


class AppConfig(AppConfig):
    """
    Configuração da aplicação principal.
    """
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'app'
