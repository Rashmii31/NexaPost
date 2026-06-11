"""
Models for products_app.

Contains:
  - Product model with name, weight, price, created_at, updated_at

This model is stored in the SECOND database (products_db.sqlite3),
as configured in settings.py and db_router.py.
"""

from django.db import models


class Product(models.Model):
    """
    Product model for the products_app.
    
    Stored in the 'products_db' SQLite database (separate from users_db).
    The database router (AppDatabaseRouter) handles this automatically.
    """

    name       = models.CharField(max_length=200, help_text="Name of the product")
    weight     = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        help_text="Weight in kilograms"
    )
    price      = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        help_text="Price in INR"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        app_label = 'products_app'
        verbose_name = 'Product'
        verbose_name_plural = 'Products'
        ordering = ['name']

    def __str__(self):
        return f"{self.name} (₹{self.price})"
