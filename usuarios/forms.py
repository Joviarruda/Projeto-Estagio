"""
forms.py - Formulários customizados para o app de usuários.

Inclui formulários para criação de usuário e autenticação, com validação de senha.
"""

from django import forms
from usuarios.models import Usuario
from django.contrib.auth.password_validation import validate_password


class UsuarioCreationForm(forms.ModelForm):
    """
    Formulário para criação de novos usuários.
    """
    password1 = forms.CharField(
        widget=forms.PasswordInput(attrs={'placeholder': '********'}),
        label='Password'
    )
    password2 = forms.CharField(
        widget=forms.PasswordInput(attrs={'placeholder': '********'}),
        label='Confirm password'
    )

    class Meta:
        model = Usuario
        fields = ['first_name', 'last_name', 'email', 'password1', 'password2']

    def clean(self):
        """
        Valida se as senhas coincidem e seguem as regras de segurança.
        """
        cleaned_data = super().clean()
        p1 = cleaned_data.get('password1')
        p2 = cleaned_data.get('password2')
        if p1 != p2:
            self.add_error('password2', "Passwords don't match")
        if p1:
            try:
                validate_password(p1)
            except forms.ValidationError as e:
                self.add_error('password1', e)
        return cleaned_data

    def save(self, commit=True):
        """
        Salva o usuário com senha criptografada e username gerado.
        """
        user = super().save(commit=False)
        user.set_password(self.cleaned_data['password1'])
        user.username = f"{user.first_name} {user.last_name}"
        if commit:
            user.save()
        return user


class AuthenticationForm(forms.Form):
    """
    Formulário de autenticação para professores e alunos.
    """
    email = forms.EmailField(max_length=254, widget=forms.EmailInput(
        attrs={'placeholder': 'Email'}))
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={'placeholder': 'Senha'}))