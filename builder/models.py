from django.db import models

# builder/models.py
from django.db import models
from django.contrib.auth.models import User

# Category for parts (e.g., CPU, RAM, Monitor)
class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name

# Individual PC components
class Component(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='components')
    name = models.CharField(max_length=200)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='component_images/')

    def __str__(self):
        return self.name

# A user's placed order
class Order(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    components = models.ManyToManyField(Component)
    total_price = models.DecimalField(max_digits=10, decimal_places=2)
    order_date = models.DateTimeField(auto_now_add=True)
    # Fake payment details
    cardholder_name = models.CharField(max_length=255)
    card_number = models.CharField(max_length=16) # Stored as string for simplicity
    
    def __str__(self):
        return f"Order #{self.id} by {self.user.username}"# Create your models here.
