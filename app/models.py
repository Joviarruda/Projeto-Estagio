"""
models.py - Modelos de dados para tarefas e entregas

Define os modelos Tarefa e TarefaConcluida, utilizados para gerenciar tarefas e submissões dos alunos.
"""

from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()


class Tarefa(models.Model):
    """
    Modelo para representar uma tarefa disponível para alunos e professores.
    """
    class Tipo_Tarefa(models.TextChoices):
        tipo1 = 'Speaking'
        tipo2 = 'Writing Task 1 General'
        tipo3 = 'Writing Task 1 Academic'
        tipo4 = 'Writing Task 2 General and Academic'

    titulo = models.CharField(max_length=200)
    descricao = models.TextField()
    anexo = models.FileField(upload_to='tarefas/')
    tipo = models.CharField(
        max_length=50, choices=Tipo_Tarefa.choices, default=Tipo_Tarefa.tipo1)

    def __str__(self):
        """
        Retorna o título da tarefa.
        """
        return self.titulo


class TarefaConcluida(models.Model):
    """
    Modelo para representar a entrega de uma tarefa por um aluno.
    """
    tarefa = models.ForeignKey(Tarefa, on_delete=models.CASCADE)
    aluno = models.ForeignKey(User, on_delete=models.CASCADE)
    arquivo = models.FileField(upload_to='tarefas_concluidas/')
    concluida_em = models.DateTimeField(auto_now_add=True)
    corrigido = models.BooleanField(default=False)

    def __str__(self):
        """
        Retorna uma string identificando a tarefa e o aluno.
        """
        return f"{self.tarefa.titulo} - {self.aluno.nome}"