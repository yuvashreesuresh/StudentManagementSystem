from django.db import models
from django.contrib.auth.models import User
# Create your models here.
class Student(models.Model):
    host = models.ForeignKey(User,on_delete=models.CASCADE,default=1)
    name = models.CharField(max_length=30)
    course = models.CharField()
    percentage = models.IntegerField()