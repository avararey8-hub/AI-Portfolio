import os

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = 'Create the initial portfolio admin from Render environment settings.'

    def handle(self, *args, **options):
        password = os.environ.get('DJANGO_SUPERUSER_PASSWORD')
        if not password:
            return

        users = get_user_model().objects
        if not users.filter(is_active=True, is_superuser=True).exists():
            users.create_superuser(username='avar', password=password)
