from django.db import models

# Create your models here.

class Business(models.Model):
    business_name = models.CharField(max_length=255)

class Category(models.Model):
    category_name = models.CharField(max_length=255)

class Budget(models.Model):
    business = models.ForeignKey(Business, on_delete=models.CASCADE)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    month = models.IntegerField()
    year = models.IntegerField()
    limit_amount = models.DecimalField(max_digits=12, decimal_places=2)
