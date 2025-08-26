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
    template_name = 'home.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user = self.request.user
        
        # Verifica se o usuário é professor
        context['is_professor'] = hasattr(user, 'tipo_usuario') and user.tipo_usuario == 'PROFESSOR'
        
        # Adiciona as tarefas ao contexto
        context['tarefas_speaking'] = Tarefa.objects.filter(tipo='Speaking')
        context['tarefas_writing_general'] = Tarefa.objects.filter(tipo='Writing Task 1 General')
        context['tarefas_writing_academic'] = Tarefa.objects.filter(tipo='Writing Task 1 Academic')
        context['tarefas_writing_2'] = Tarefa.objects.filter(tipo='Writing Task 2 General and Academic')
        return context

class TarefasView(LoginRequiredMixin, DetailView):
    model = Tarefa
    template_name = 'tarefas.html'
    context_object_name = 'tarefa'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user = self.request.user
        tarefa = self.get_object()
        
        # Verifica se o usuário é professor
        context['is_professor'] = hasattr(user, 'tipo_usuario') and user.tipo_usuario == 'PROFESSOR'
        
        if context['is_professor']:
            # Para professores: mostrar todas as submissões ordenadas por data
            context['submissions'] = TarefaConcluida.objects.filter(
                tarefa=tarefa
            ).order_by('-concluida_em')
        else:
            # Para alunos: mostrar apenas sua submissão
            context['user_submission'] = TarefaConcluida.objects.filter(
                tarefa=tarefa, 
                aluno=user
            ).first()
        
        return context
    
    def post(self, request, *args, **kwargs):
        # Processar entrega de tarefa
        tarefa = self.get_object()
        user = request.user
        
        # Verificar se é aluno e se ainda não entregou
        if hasattr(user, 'tipo_usuario') and user.tipo_usuario == 'PROFESSOR':
            messages.error(request, "Teachers cannot submit assignments.")
            return redirect('tarefas', pk=tarefa.id)
        
        # Verificar se já entregou
        if TarefaConcluida.objects.filter(tarefa=tarefa, aluno=user).exists():
            messages.error(request, "You have already submitted this assignment.")
            return redirect('tarefas', pk=tarefa.id)
        
        # Verificar se arquivo foi enviado
        arquivo = request.FILES.get('arquivo')
        if not arquivo:
            messages.error(request, "Please select a file to submit.")
            return redirect('tarefas', pk=tarefa.id)
        
        try:
            # Criar a submissão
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
    def get(self, request):
        return render(request, 'criar_tarefa.html')

    def post(self, request):
        titulo = request.POST.get('titulo')
        descricao = request.POST.get('descricao')
        tipo = request.POST.get('tipo')
        anexo = request.FILES.get('anexo')

        # Cria e salva a nova tarefa
        Tarefa.objects.create(
            titulo=titulo,
            descricao=descricao,
            tipo=tipo,
            anexo=anexo
        )
        return redirect('home')

class EditarTarefaView(LoginRequiredMixin, View):
    def get(self, request, pk):
        tarefa = Tarefa.objects.get(pk=pk)
        return render(request, 'editar_tarefa.html', {'tarefa': tarefa})

    def post(self, request, pk):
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
    tarefa = get_object_or_404(Tarefa, pk=pk)
    # Verifica se o usuário é professor
    if not hasattr(request.user, 'tipo_usuario') or request.user.tipo_usuario != 'PROFESSOR':
        return HttpResponseForbidden("Você não tem permissão para deletar esta tarefa.")
    tarefa.delete()
    return redirect('home')
