from .models import User


class UserService:
    @staticmethod
    def register_service(**form_data):
        email = form_data.get('email')
        first_name = form_data.get('first_name')
        last_name = form_data.get('last_name')
        phone_number = form_data.get('phone_number')
        password = form_data.get('password')

        user = User.objects.create_user(
            email=email,
            first_name=first_name,
            last_name=last_name,
            phone_number=phone_number,
            password=password
        )

        return user
