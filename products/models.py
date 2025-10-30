from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=100, help_text="Enter the product name.")
    price = models.DecimalField(max_digits=8, decimal_places=2, help_text="Set the product price.")
    image = models.ImageField(upload_to='products/', blank=True, null=True, help_text="Upload a product image.")
    quantity = models.PositiveIntegerField(help_text="Available stock quantity.")

    def __str__(self):
        return self.name
