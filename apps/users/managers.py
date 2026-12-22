import secrets
from django.contrib.auth.models import UserManager
from django.utils.translation import gettext_lazy as _


class CustomUserManager(UserManager):
    def _generate_username(self):
        return secrets.token_urlsafe(16)

    def _create_user(self, email, password, **extra_fields):
        if not email:
            raise ValueError(_('Email must be entered'))

        if not password:
            raise ValueError(_('Password must be entered'))

        email = self.normalize_email(email).lower()
        username = self._generate_username()
        user = self.model(email=email, username=username, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_user(self, email, password, **extra_fields):
        extra_fields.setdefault('is_staff', False)
        extra_fields.setdefault('is_superuser', False)

        user = self._create_user(
            email=email, password=password, **extra_fields)
        return user

    def create_superuser(self, email, password, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)

        if extra_fields.get('is_staff') is False:
            raise ValueError(_('Superuser must have is_staff=True'))
        if extra_fields.get('is_superuser') is False:
            raise ValueError(_('Superuser must have is_superuser=True'))

        user = self._create_user(
            email=email, password=password, **extra_fields)
        return user
