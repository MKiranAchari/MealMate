from django.db import models

# Create your models here.
class Promotion(models.Model):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
