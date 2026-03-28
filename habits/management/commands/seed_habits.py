from django.core.management.base import BaseCommand
from habits.models import Category, Habit

class Command(BaseCommand):
    help = 'Seeds the database with default categories and habits'

    def handle(self, *args, **kwargs):
        categories = [
            {'name': 'Personal', 'color': '#3b82f6'},
            {'name': 'Religious', 'color': '#10b981'},
            {'name': 'Health', 'color': '#ef4444'},
            {'name': 'Professional', 'color': '#8b5cf6'},
            {'name': 'Mental', 'color': '#f59e0b'}
        ]

        for cat_data in categories:
            Category.objects.get_or_create(name=cat_data['name'], defaults={'color': cat_data['color']})
            self.stdout.write(self.style.SUCCESS(f"Created/Verified category: {cat_data['name']}"))

        health = Category.objects.get(name='Health')
        Habit.objects.get_or_create(category=health, name='Drink 8 glasses of water')
        Habit.objects.get_or_create(category=health, name='Morning Jog')

        personal = Category.objects.get(name='Personal')
        Habit.objects.get_or_create(category=personal, name='Read 10 pages')

        self.stdout.write(self.style.SUCCESS('Successfully seeded the Neon database!'))
