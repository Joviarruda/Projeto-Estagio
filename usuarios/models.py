"""
models.py - Modelos de dados para o app de usuários.

Define o modelo customizado Usuario, incluindo o campo tipo_usuario.
"""

from django.db import models
from django.contrib.auth.models import AbstractUser


class Usuario(AbstractUser):
    """
    Modelo customizado de usuário, com campo para tipo de usuário (Aluno ou Professor).
    """
    class Tipo_Usuario(models.TextChoices):
        ALUNO = 'ALUNO'
        PROFESSOR = 'PROFESSOR'

    tipo_usuario = models.CharField(
        max_length=10,
        choices=Tipo_Usuario.choices,
        default=Tipo_Usuario.ALUNO
    )

    def __str__(self):
        """
        Retorna a representação em string do usuário.
        """
        return self.username