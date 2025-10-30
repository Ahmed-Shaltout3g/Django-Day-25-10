from django.db import models
from products.models import Product

class Order(models.Model):
    user_name = models.CharField(max_length=100, help_text="Enter your full name.")
    address = models.CharField(max_length=200, help_text="Enter delivery address.")
    email = models.EmailField(help_text="Enter a valid email address.")
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    product_quantity = models.PositiveIntegerField(help_text="Enter desired quantity.")

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Order #{self.id} - {self.user_name}"
