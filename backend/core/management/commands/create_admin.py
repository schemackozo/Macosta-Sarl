from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from django.db import transaction

User = get_user_model()

class Command(BaseCommand):
    help = 'Create an admin user for the dashboard'

    def add_arguments(self, parser):
        parser.add_argument('--username', type=str, default='admin', help='Admin username')
        parser.add_argument('--email', type=str, default='admin@macosta.com', help='Admin email')
        parser.add_argument('--password', type=str, default='admin123', help='Admin password')

    def handle(self, *args, **options):
        username = options['username']
        email = options['email']
        password = options['password']

        if not User.objects.filter(username=username).exists():
            with transaction.atomic():
                user = User.objects.create_superuser(
                    username=username,
                    email=email,
                    password=password
                )
                # Create UserProfile with admin role
                from core.models import UserProfile
                UserProfile.objects.create(
                    user=user,
                    role='admin'
                )
                self.stdout.write(self.style.SUCCESS(f'Admin user "{username}" created successfully with profile role: admin'))
        else:
            # Update existing user's profile if needed
            user = User.objects.get(username=username)
            from core.models import UserProfile
            profile, created = UserProfile.objects.get_or_create(user=user)
            if profile.role != 'admin':
                profile.role = 'admin'
                profile.save()
                self.stdout.write(self.style.SUCCESS(f'Updated user "{username}" profile role to admin'))
            else:
                self.stdout.write(self.style.WARNING(f'Admin user "{username}" already exists with admin profile'))
