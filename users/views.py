from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
#Criar formularios de usuario automaticamente com django.

def register(request):
    if request.method == 'POST': #condição que inicia ao registrarmos algum dado
        form = UserCreationForm(request.POST) #coletados os dados enviados
        if form.is_valid():
            form.save()
            username = form.cleaned_data.get('username') #formata o nome do usuario e exibe com get
            messages.success(request, f'Cadastro efetuado com sucesso! {username}')
            return redirect('blog-home')
    else:
        form = UserCreationForm()
    return render(request, 'users/register.html', {'form': form})
