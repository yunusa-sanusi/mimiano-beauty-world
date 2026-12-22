from django import forms
from django.contrib.auth import authenticate
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError

from .models import User


class RegisterForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput(
        attrs={
            'class': 'form-control border-bottom',
            'placeholder': 'Password'
        }
    ))
    confirm_password = forms.CharField(widget=forms.PasswordInput(
        attrs={
            'class': 'form-control border-bottom',
            'placeholder': 'Confirm Password'
        }
    ))

    class Meta:
        model = User
        fields = ['email', 'first_name', 'last_name', 'phone_number']

        widgets = {
            'email': forms.EmailInput(attrs={
                'class': 'form-control border-bottom',
                'placeholder': 'Email'
            }),
            'first_name': forms.TextInput(attrs={
                'class': 'form-control border-bottom',
                'placeholder': 'First Name'
            }),
            'last_name': forms.TextInput(attrs={
                'class': 'form-control border-bottom',
                'placeholder': 'Last Name'
            }),
            'phone_number': forms.TextInput(attrs={
                'class': 'form-control border-bottom',
                'placeholder': 'Phone'
            }),
        }

    def clean_email(self):
        email = self.cleaned_data['email'].lower()

        if User.objects.filter(email=email).exists():
            self.add_error(
                'email', 'An account with this email already exists')
        return email

    def clean_first_name(self):
        first_name = self.cleaned_data['first_name']
        return first_name.capitalize()

    def clean_last_name(self):
        last_name = self.cleaned_data['last_name']
        return last_name.capitalize()

    def clean_password(self):
        password = self.cleaned_data.get('password')

        validate_password(password)

        return password

    def clean_confirm_password(self):
        password = self.cleaned_data.get('confirm_password')

        validate_password(password)

        return password

    def clean(self):
        cleaned_data = super().clean()

        password = cleaned_data.get('password')
        password2 = cleaned_data.get('confirm_password')

        if (password != password2):
            self.add_error('confirm_password', 'Passwords do not match')

        return cleaned_data


class LoginForm(forms.Form):
    email = forms.EmailField(widget=forms.EmailInput(
        attrs={
            'class': 'form-control border-bottom',
            'placeholder': 'Email'
        }
    ))

    password = forms.CharField(widget=forms.PasswordInput(
        attrs={
            'class': 'form-control border-bottom',
            'placeholder': 'Password'
        }
    ))

    def clean_email(self):
        return self.cleaned_data['email'].lower()

    def clean(self):
        cleaned_data = super().clean()

        email = cleaned_data.get('email')
        password = cleaned_data.get('password')

        user = authenticate(email=email, password=password)

        if user is None:
            raise ValidationError('Email or Password is incorrect')

        self.user = user
        return cleaned_data
