from django.core.management.base import BaseCommand
from users.models import User


class Command(BaseCommand):
    help = "Seed users"

    def handle(self, *args, **kwargs):

        users = [
            {
                "name": "Riya",
                "email": "riya@gmail.com",
                "phone_no": "9876543210",
                "user_type": "Admin",
                "dob": "1990-01-01",
                "password": "password123",
            },
            {
                "name": "John",
                "email": "john@gmail.com",
                "phone_no": "9876543211",
                "user_type": "Customer",
                "dob": "1995-05-05",
                "password": "password123",
            },
        ]

        for user_data in users:
            password = user_data.pop("password", None)
            user = User(**user_data)
            if password:
                user.set_password(password)
            user.save()

        self.stdout.write(self.style.SUCCESS("Users seeded successfully"))
