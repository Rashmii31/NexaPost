"""
URL Configuration for tradexa_project.
"""

from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    # Django admin panel
    path('admin/', admin.site.urls),

    # Users app routes (home, register, login, logout, posts)
    path('', include('users_app.urls')),

    # Products app routes
    path('products/', include('products_app.urls')),
]
