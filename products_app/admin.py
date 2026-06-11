"""
Admin configuration for products_app.

Registers the Product model on the Django admin dashboard.
"""

from django.contrib import admin
from .models import Product


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    """Admin view for the Product model."""

    list_display   = ('id', 'name', 'weight', 'price', 'created_at', 'updated_at')
    list_filter    = ('created_at',)
    search_fields  = ('name',)
    ordering       = ('name',)
    readonly_fields = ('created_at', 'updated_at')

    # Show price with currency symbol in list
    def price_display(self, obj):
        return f"₹{obj.price}"
    price_display.short_description = 'Price (INR)'
