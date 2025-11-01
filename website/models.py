from string import digits

from django.db import models

class Course(models.Model):
    name = models.CharField(max_length=100)
    lesson = models.CharField(max_length=100)
    length = models.IntegerField(null=True)
    teacher = models.CharField(max_length=100)
    cost = models.DecimalField(null=True, decimal_places=2, max_digits=100)





