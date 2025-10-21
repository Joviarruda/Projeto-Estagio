"""
WSGI config for ielts_app project.

Este arquivo expõe o WSGI callable como uma variável de módulo chamada ``application``.
Utilizado para servir o projeto Django em servidores WSGI.

Funções:
    get_wsgi_application: Retorna a aplicação WSGI configurada.
"""

import os
from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ielts_app.settings')

application = get_wsgi_application()
