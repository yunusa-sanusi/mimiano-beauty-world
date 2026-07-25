from django.shortcuts import render, redirect

from .forms import RegisterForm
from .services import UserService


def dashboard(request):
    return render(request, 'dashboard.html', context={'title': 'Dashboard'})


def user_login(request):
    return render(request, 'sign-in.html', context={'title': 'Login'})


def register_user(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            UserService.register_service(**form.cleaned_data)
            return redirect('users:login')
    else:
        form = RegisterForm()

    context = {
        'title': 'Register',
        'form': form
    }
    return render(request, 'sign-up.html', context)
