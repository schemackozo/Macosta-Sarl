from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from rest_framework.authtoken.models import Token

User = get_user_model()

class Command(BaseCommand):
    help = 'Create or retrieve an auth token for a user'

    def add_arguments(self, parser):
        parser.add_argument('--username', type=str, default='admin', help='Username')

    def handle(self, *args, **options):
        username = options['username']
        
        try:
            user = User.objects.get(username=username)
            token, created = Token.objects.get_or_create(user=user)
            if created:
                self.stdout.write(self.style.SUCCESS(f'Token created for user "{username}"'))
            else:
                self.stdout.write(self.style.SUCCESS(f'Token already exists for user "{username}"'))
            self.stdout.write(f'Token: {token.key}')
        except User.DoesNotExist:
            self.stdout.write(self.style.ERROR(f'User "{username}" does not exist'))
