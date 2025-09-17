from django.db import models

# Create your models here.
class Student(models.Model):
    name = models.CharField(max_length=100)
    studentid =models.CharField(max_length=20)
    is_present =models.BooleanField(default=False)
    date =models.DateField()
