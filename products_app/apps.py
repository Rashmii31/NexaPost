"""
AppConfig for products_app.
"""

from django.apps import AppConfig


class ProductsAppConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'products_app'
    verbose_name = 'Products'
