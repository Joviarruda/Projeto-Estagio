"""
urls.py - Rotas do app de usuários.

Define as URLs para login e cadastro de usuários.
"""

from django.urls import path
from . import views

urlpatterns = [
    path("", views.LoginView.as_view(), name="login"),
    path('cadastro/', views.CadastroView.as_view(), name='cadastro'),
]