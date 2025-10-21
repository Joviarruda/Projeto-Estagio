"""
admin.py - Configuração do Django Admin para o modelo Usuario.

Este arquivo registra o modelo Usuario no painel administrativo do Django,
permitindo a gestão dos usuários, incluindo campos personalizados como tipo_usuario.
"""

from django.contrib import admin
from .models import Usuario
from django.contrib.auth.admin import UserAdmin


class UsuarioAdmin(UserAdmin):
    """
    Customização do painel administrativo para o modelo Usuario.
    """
    model = Usuario

    list_display = ('username', 'email', 'tipo_usuario', 'is_staff')

    fieldsets = (
        (None, {'fields': ('username', 'password')}),
        ('Personal info', {'fields': ('email', 'first_name', 'last_name')}),
        ('Permissions', {'fields': ('is_active', 'is_staff',
         'is_superuser', 'groups', 'user_permissions')}),
        ('Important dates', {'fields': ('last_login', 'date_joined')}),
        ('Tipo de Usuário', {'fields': ('tipo_usuario',)}),
    )

    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('username', 'email', 'password1', 'password2', 'tipo_usuario'),
        }),
    )

    search_fields = ('username', 'email', 'first_name', 'last_name')
    ordering = ('username',)
    filter_fields = ('tipo_usuario', 'is_staff')


admin.site.register(Usuario, UsuarioAdmin)