from django.db import models
# Create your models here.


class product(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    category = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField()
    rating = models.DecimalField(max_digits=3, decimal_places=2)
    brand = models.CharField(max_length=255)


def __str__(self):
    return self.title
