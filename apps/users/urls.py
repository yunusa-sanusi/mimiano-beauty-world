from django.urls import path

from . import views

app_name = 'users'
urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('auth/login/', views.user_login, name='login'),
    path('auth/logout/', views.logout_user, name='logout'),
    path('auth/register/', views.register_user, name='register'),
]
