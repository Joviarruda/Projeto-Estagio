"""
urls.py - Rotas principais do projeto ielts_app

Define as URLs globais do projeto, incluindo rotas para os aplicativos
'usuarios', 'app' e a interface administrativa do Django.

Variáveis:
    urlpatterns: Lista de padrões de URL para roteamento.
"""
from django.contrib import admin
from django.urls import include, path
from django.conf.urls.static import static
from django.conf import settings

urlpatterns = [
    path("", include("usuarios.urls")),
    path("", include("app.urls")),
    path("admin/", admin.site.urls),
] + static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)