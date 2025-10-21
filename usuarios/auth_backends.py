"""
auth_backends.py - Backend de autenticação customizado.

Permite autenticação de usuários utilizando o email ao invés do username.
"""

from django.contrib.auth.backends import BaseBackend
from django.contrib.auth import get_user_model

UserModel = get_user_model()


class EmailBackend(BaseBackend):
    """
    Backend de autenticação por email.
    """

    def authenticate(self, request, username=None, password=None, **kwargs):
        """
        Autentica o usuário usando email e senha.
        """
        try:
            user = UserModel.objects.get(email=username)
        except UserModel.DoesNotExist:
            return None
        if user.check_password(password):
            return user
        return None

    def get_user(self, user_id):
        """
        Retorna o usuário pelo ID.
        """
        try:
            return UserModel.objects.get(pk=user_id)
        except UserModel.DoesNotExist:
            return None