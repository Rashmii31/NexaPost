"""
URL patterns for users_app.
"""

from django.urls import path
from . import views

urlpatterns = [
    # Home page
    path('', views.home_view, name='home'),

    # About Project page
    path('about/', views.about_view, name='about'),

    # Authentication
    path('register/', views.register_view, name='register'),
    path('login/',    views.login_view,    name='login'),
    path('logout/',   views.logout_view,   name='logout'),

    # Posts
    path('posts/',        views.posts_list_view,  name='posts_list'),
    path('posts/create/', views.create_post_view, name='create_post'),
]
