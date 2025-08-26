from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.views.generic import FormView
from django.views.generic.edit import CreateView
from usuarios.forms import AuthenticationForm
from usuarios.forms import UsuarioCreationForm
from django.contrib.auth import authenticate, login

class LoginView(FormView):
    def get(self, request):
        form = AuthenticationForm()
        return render(request, 'login.html', {'form': form})

    def post(self, request):
        form = AuthenticationForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']
            user = authenticate(request, username=email, password=password)
            if user is not None:
                login(request, user)
                return redirect('home')
            else:
                form.add_error(None, 'Email ou senha incorretos.')
        return render(request, 'login.html', {'form': form})

class CadastroView(CreateView):
    template_name = 'cadastro.html'
    form_class = UsuarioCreationForm
    success_url = reverse_lazy('home')
    


