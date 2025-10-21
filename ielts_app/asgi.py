"""
ASGI config for ielts_app project.

Este arquivo expõe o ASGI callable como uma variável de módulo chamada ``application``.
Utilizado para servir o projeto Django em servidores ASGI.

Funções:
    get_asgi_application: Retorna a aplicação ASGI configurada.
"""

import os
from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ielts_app.settings')

application = get_asgi_application()
