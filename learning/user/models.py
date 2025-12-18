from django.db import models

# Create your models here.

class User(models.Model):
    full_name = models.CharField(max_length=30)
    age = models.IntegerField()
    hobby = models.TextField()

    def __str__(self):
        return f'{self.full_name}'
