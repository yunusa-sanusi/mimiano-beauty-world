from django.test import TestCase
from django.urls import reverse

from .models import User


class EmailCaseTests(TestCase):
    password = 'Str0ng-pass-99'

    def register(self, email):
        return self.client.post(reverse('users:register'), {
            'email': email,
            'first_name': 'Ada',
            'last_name': 'Okafor',
            'phone_number': '08012345678',
            'password': self.password,
            'confirm_password': self.password,
        })

    def test_email_is_stored_lowercase(self):
        self.register('Ada@Example.COM')
        self.assertEqual(User.objects.get().email, 'ada@example.com')

    def test_duplicate_email_with_different_case_is_rejected(self):
        self.register('ada@example.com')
        response = self.register('ADA@example.com')
        # form shown again, with errors
        self.assertEqual(response.status_code, 200)
        self.assertEqual(User.objects.count(), 1)

    def test_login_ignores_email_case(self):
        self.register('ada@example.com')
        response = self.client.post(reverse('users:login'), {
            'email': 'ADA@Example.com',
            'password': self.password,
        })
        self.assertRedirects(response, reverse('users:dashboard'))


class LogoutTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            email='ada@example.com', password='Str0ng-pass-99')
        self.client.force_login(self.user)

    def test_get_does_not_log_out(self):
        response = self.client.get(reverse('users:logout'))
        self.assertEqual(response.status_code, 405)
        self.assertIn('_auth_user_id', self.client.session)

    def test_post_logs_out(self):
        response = self.client.post(reverse('users:logout'))
        self.assertRedirects(response, reverse('users:login'))
        self.assertNotIn('_auth_user_id', self.client.session)
