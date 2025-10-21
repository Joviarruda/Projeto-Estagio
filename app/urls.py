"""
urls.py - Rotas para funcionalidades de tarefas

Define as URLs para exibir, criar, editar e deletar tarefas, além da página inicial.
"""
from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('home/', views.HomeView.as_view(), name='home'),
    path('tarefas/<int:pk>/', views.TarefasView.as_view(), name='tarefas'),
    path('criar_tarefa/', views.CriarTarefaView.as_view(), name='criar_tarefa'),
    path('editar_tarefa/<int:pk>/',
         views.EditarTarefaView.as_view(), name='editar_tarefa'),
    path('deletar_tarefa/<int:pk>/', views.deletar_tarefa, name='deletar_tarefa'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
