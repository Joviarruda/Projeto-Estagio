from django.db import models
from django.contrib.auth.models import AbstractUser


class Usuario(AbstractUser):    
    class Tipo_Usuario(models.TextChoices):
        ALUNO = 'ALUNO'
        PROFESSOR = 'PROFESSOR'
    
    tipo_usuario = models.CharField(
        max_length=10,
        choices=Tipo_Usuario.choices,
        default=Tipo_Usuario.ALUNO  # Valor padrão definido aqui
    )
    
    def __str__(self):
        return self.username

        