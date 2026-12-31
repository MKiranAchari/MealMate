from django.db import models

# Create your models here.
class User(models.Model):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

    username = models.CharField(max_length=100, unique=True)
    password = models.CharField(max_length=20)
    email = models.EmailField(unique=True)
    mobile = models.IntegerField()
    address = models.TextField(max_length=100)

    def __str__(self):
        return self.username


class Customer(models.Model):
    username = models.CharField(max_length=100, unique=True)
    password = models.CharField(max_length=20)
    email = models.EmailField(unique=True)

    def __str__(self):
        return self.username