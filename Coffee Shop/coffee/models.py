from django.db import models

class Coffee(models.Model):
    name = models.CharField(max_length=25)
    price = models.FloatField()
    quantity =  models.IntegerField()
    image = models.CharField()
