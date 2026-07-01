from django.core.management.base import BaseCommand
from django.utils import timezone
from games.models import GameKey


# Custom command class MUST inherit from BaseCommand
class Command(BaseCommand):
    # Help text displayed when running: python manage.py check_expired_keys --help
    help = 'Mark active keys whose expiry has passed as expired.'

    # The handle method is the core execution logic invoked when running the command
    def handle(self, *args, **options):
        # expires_at__lte (Less Than or Equal to) filters for expirations in the past
        expired_keys = GameKey.objects.filter(
            expires_at__lte=timezone.now(),
            status='active'
        )
        
        # .update() modifies all queried rows with a single SQL query:
        count = expired_keys.update(status='expired')
        
        # self.stdout.write displays outputs in the console. self.style.SUCCESS makes it green!
        self.stdout.write(self.style.SUCCESS(f'Expired {count} keys.'))
