# builder/management/commands/populate_data.py
import random
from django.core.management.base import BaseCommand
from faker import Faker
from builder.models import Category, Component

class Command(BaseCommand):
    help = 'Populates the database with random PC components'

    def handle(self, *args, **kwargs):
        self.stdout.write("Deleting old data...")
        Component.objects.all().delete()
        Category.objects.all().delete()

        fake = Faker()
        
        categories_list = ['CPU', 'Motherboard', 'RAM', 'HDD', 'Cabinet', 'SMPS', 'Monitor', 'Keyboard', 'Mouse', 'Cables']
        
        self.stdout.write("Creating new data...")
        for cat_name in categories_list:
            category = Category.objects.create(name=cat_name)
            for _ in range(5): # Create 5 components per category
                Component.objects.create(
                    category=category,
                    name=f"{cat_name} Model {fake.bothify(text='??-####')}",
                    description=fake.sentence(nb_words=15),
                    price=round(random.uniform(50.0, 800.0), 2),
                    # You need to have a placeholder image in 'media/placeholder.jpg'
                    image='placeholder.jpg' 
                )
        
        self.stdout.write(self.style.SUCCESS('Successfully populated the database!'))