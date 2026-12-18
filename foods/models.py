
from django.db import models


class Food(models.Model):

    lists = [
        ('starter', 'Starter'),
        ('main_course', 'Main Course'),
        ('dessert', 'Dessert'),
        ('beverage', 'Beverage'),
    ]

    food_type_choices = [
        ('veg', 'Vegetarian'),
        ('non_veg', 'Non-Vegetarian'),
    ]

    name = models.CharField(max_length=100)
    category = models.CharField(max_length=20, choices=lists)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    food_type = models.CharField(max_length=10, choices=food_type_choices)
    availability = models.BooleanField(default=True)

    def __str__(self):
        return self.name
