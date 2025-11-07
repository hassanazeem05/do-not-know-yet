from django.db import models
from django.contrib.auth.models import User

class Store(models.Model):
    owner = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Product(models.Model):
    store = models.ForeignKey(Store, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    price = models.PositiveIntegerField()
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name

class Order(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    buyer = models.ForeignKey(User, on_delete=models.CASCADE, related_name='orders')
    seller_paid = models.BooleanField(default=False)
    confirmed = models.BooleanField(default=False)
    total_price = models.PositiveIntegerField()
    fee = models.FloatField(default=0)

    def calculate_fee(self):
        if self.total_price < 1000:
            self.fee = self.total_price * 0.05
        else:
            self.fee = self.total_price * 0.10
        self.save()

    def __str__(self):
        return f"Order #{self.id} - {self.product.name}"
