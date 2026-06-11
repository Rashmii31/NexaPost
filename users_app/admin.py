"""
Admin configuration for users_app.

Registers User and Post models on the Django admin dashboard.
"""

from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User, Post


# ------------------------------------------------------------------
# User Admin
# ------------------------------------------------------------------
@admin.register(User)
class UserAdmin(BaseUserAdmin):
    """
    Custom admin view for the User model.
    Extends Django's built-in UserAdmin for password hashing support.
    """

    # Columns shown in the user list page
    list_display  = ('username', 'email', 'first_name', 'last_name', 'is_staff', 'date_joined')
    list_filter   = ('is_staff', 'is_active')
    search_fields = ('username', 'email', 'first_name', 'last_name')
    ordering      = ('-date_joined',)

    # Fields shown when VIEWING/EDITING a user
    fieldsets = (
        ('Login Info',   {'fields': ('username', 'password')}),
        ('Personal Info', {'fields': ('first_name', 'last_name', 'email')}),
        ('Permissions',  {'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
        ('Dates',        {'fields': ('date_joined', 'last_login')}),
    )
    readonly_fields = ('date_joined', 'last_login')

    # Fields shown when CREATING a new user via admin
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('username', 'email', 'first_name', 'last_name', 'password1', 'password2'),
        }),
    )


# ------------------------------------------------------------------
# Post Admin
# ------------------------------------------------------------------
@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    """Admin view for the Post model."""

    list_display  = ('id', 'user', 'short_text', 'created_at', 'updated_at')
    list_filter   = ('created_at',)
    search_fields = ('user__username', 'text')
    ordering      = ('-created_at',)
    readonly_fields = ('created_at', 'updated_at')

    def short_text(self, obj):
        """Show a short preview of the post text in the list view."""
        return obj.text[:60] + '...' if len(obj.text) > 60 else obj.text
    short_text.short_description = 'Post Preview'
