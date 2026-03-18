from django.db import models

# Create your models here.
class Employee (models.Model):
    name=models.CharField(max_length=50)
    age=models.IntegerField()
    contact=models.IntegerField()
    city=models.CharField(max_length=50)