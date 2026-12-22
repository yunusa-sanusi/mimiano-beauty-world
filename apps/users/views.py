from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST

from .forms import RegisterForm, LoginForm
from .services import UserService


@login_required(login_url='users:login')
def dashboard(request):
    return render(request, 'dashboard.html', context={'title': 'Dashboard'})


def user_login(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            login(request, form.user)
            return redirect('users:dashboard')
        else:
            print(form.errors)
    else:
        form = LoginForm()
    return render(request, 'sign-in.html', context={'title': 'Login', 'form': form})


def register_user(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            UserService.register_service(**form.cleaned_data)
            return redirect('users:login')
        else:
            print(form.errors)
    else:
        form = RegisterForm()

    context = {
        'title': 'Register',
        'form': form
    }
    return render(request, 'sign-up.html', context)


@require_POST
def logout_user(request):
    logout(request)
    return redirect("users:login")
