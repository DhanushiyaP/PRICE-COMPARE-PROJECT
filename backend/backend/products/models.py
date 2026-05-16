from django.db import models


class Product(models.Model):
    name = models.CharField(max_length=100)
    brand = models.CharField(max_length=100)
    image = models.URLField()


class Store(models.Model):
    name = models.CharField(max_length=100)


class Price(models.Model):
    product = models.ForeignKey(
        Product,
        related_name='prices',
        on_delete=models.CASCADE
    )
    store = models.ForeignKey(Store, on_delete=models.CASCADE)
    price = models.FloatField()
    product_link = models.URLField()


class Review(models.Model):
    product = models.ForeignKey(
        Product,
        related_name='reviews',
        on_delete=models.CASCADE
    )
    username = models.CharField(max_length=100, null=True, blank=True)
    comment = models.TextField()
    is_like = models.BooleanField()