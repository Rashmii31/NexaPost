"""
Views for products_app.
"""

from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Product


@login_required(login_url='/login/')
def products_list_view(request):
    """Show all products. Only accessible to logged-in users."""
    products = Product.objects.using('products_db').all()
    return render(request, 'products_app/products_list.html', {'products': products})
