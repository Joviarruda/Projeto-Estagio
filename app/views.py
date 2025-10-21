"""
views.py - Views para gerenciamento de tarefas e controle de acesso.

Contém as views para exibir, criar, editar e deletar tarefas, além de controlar permissões de alunos e professores.
"""

from django.shortcuts import render, redirect
from django.views.generic import TemplateView
from django.views.generic import DetailView
from django.views import View
from .models import Tarefa, TarefaConcluida
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib import messages
from django.views.decorators.http import require_POST
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from django.shortcuts import get_object_or_404


class HomeView(LoginRequiredMixin, TemplateView):
    """
    View para exibir a página inicial com as tarefas disponíveis.
    """
    template_name = 'home.html'

    def get_context_data(self, **kwargs):
        """
        Adiciona informações sobre o usuário e tarefas ao contexto.
        """
        context = super().get_context_data(**kwargs)
        user = self.request.user
        context['is_professor'] = hasattr(
            user, 'tipo_usuario') and user.tipo_usuario == 'PROFESSOR'
        context['tarefas_speaking'] = Tarefa.objects.filter(tipo='Speaking')
        context['tarefas_writing_general'] = Tarefa.objects.filter(
            tipo='Writing Task 1 General')
        context['tarefas_writing_academic'] = Tarefa.objects.filter(
            tipo='Writing Task 1 Academic')
        context['tarefas_writing_2'] = Tarefa.objects.filter(
            tipo='Writing Task 2 General and Academic')
        return context


class TarefasView(LoginRequiredMixin, DetailView):
    """
    View para exibir detalhes de uma tarefa e submissões.
    """
    model = Tarefa
    template_name = 'tarefas.html'
    context_object_name = 'tarefa'

    def get_context_data(self, **kwargs):
        """
        Adiciona informações sobre submissões ao contexto, diferenciando professor e aluno.
        """
        context = super().get_context_data(**kwargs)
        user = self.request.user
        tarefa = self.get_object()
        context['is_professor'] = hasattr(
            user, 'tipo_usuario') and user.tipo_usuario == 'PROFESSOR'
        if context['is_professor']:
            context['submissions'] = TarefaConcluida.objects.filter(
                tarefa=tarefa
            ).order_by('-concluida_em')
        else:
            context['user_submission'] = TarefaConcluida.objects.filter(
                tarefa=tarefa,
                aluno=user
            ).first()
        return context

    def post(self, request, *args, **kwargs):
        """
        Processa a entrega de tarefa por um aluno.
        """
        tarefa = self.get_object()
        user = request.user
        if hasattr(user, 'tipo_usuario') and user.tipo_usuario == 'PROFESSOR':
            messages.error(request, "Teachers cannot submit assignments.")
            return redirect('tarefas', pk=tarefa.id)
        if TarefaConcluida.objects.filter(tarefa=tarefa, aluno=user).exists():
            messages.error(
                request, "You have already submitted this assignment.")
            return redirect('tarefas', pk=tarefa.id)
        arquivo = request.FILES.get('arquivo')
        if not arquivo:
            messages.error(request, "Please select a file to submit.")
            return redirect('tarefas', pk=tarefa.id)
        try:
            TarefaConcluida.objects.create(
                tarefa=tarefa,
                aluno=user,
                arquivo=arquivo
            )
            messages.success(request, "Assignment submitted successfully!")
        except Exception as e:
            messages.error(request, f"Error submitting assignment: {str(e)}")
        return redirect('tarefas', pk=tarefa.id)


class CriarTarefaView(LoginRequiredMixin, View):
    """
    View para criar uma nova tarefa.
    """

    def get(self, request):
        """
        Exibe o formulário de criação de tarefa.
        """
        return render(request, 'criar_tarefa.html')

    def post(self, request):
        """
        Processa o formulário de criação de tarefa.
        """
        titulo = request.POST.get('titulo')
        descricao = request.POST.get('descricao')
        tipo = request.POST.get('tipo')
        anexo = request.FILES.get('anexo')
        Tarefa.objects.create(
            titulo=titulo,
            descricao=descricao,
            tipo=tipo,
            anexo=anexo
        )
        return redirect('home')


class EditarTarefaView(LoginRequiredMixin, View):
    """
    View para editar uma tarefa existente.
    """

    def get(self, request, pk):
        """
        Exibe o formulário de edição de tarefa.
        """
        tarefa = Tarefa.objects.get(pk=pk)
        return render(request, 'editar_tarefa.html', {'tarefa': tarefa})

    def post(self, request, pk):
        """
        Processa o formulário de edição de tarefa.
        """
        tarefa = Tarefa.objects.get(pk=pk)
        tarefa.titulo = request.POST.get('titulo')
        tarefa.descricao = request.POST.get('descricao')
        tarefa.tipo = request.POST.get('tipo')
        if request.FILES.get('anexo'):
            tarefa.anexo = request.FILES.get('anexo')
        tarefa.save()
        return redirect('tarefas', pk=pk)


@login_required
@require_POST
def deletar_tarefa(request, pk):
    """
    View para deletar uma tarefa, disponível apenas para professores.
    """
    tarefa = get_object_or_404(Tarefa, pk=pk)
    if not hasattr(request.user, 'tipo_usuario') or request.user.tipo_usuario != 'PROFESSOR':
        return HttpResponseForbidden("Você não tem permissão para deletar esta tarefa.")
    tarefa.delete()
    return redirect('home')