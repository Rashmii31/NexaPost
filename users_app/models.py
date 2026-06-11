"""
Models for users_app.

Contains:
  1. User  - Custom user model with first_name, last_name, email, username, password
  2. Post  - A post created by a User

IMPORTANT NOTE on Foreign Key (as per assignment requirement):
  The ForeignKey from Post → User exists ONLY at the Django/Python model level.
  We use `db_constraint=False` so Django will NOT create an actual foreign key
  constraint in the SQLite database. This means:
    - Django will still let you do  post.user  to get the related User object.
    - The database table will NOT have a FOREIGN KEY clause for this column.
  This satisfies the requirement: "Foreign key relationship exists between User
  and Post on Model level, not on Database level."
"""

from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin


# ------------------------------------------------------------------
# Custom User Manager
# ------------------------------------------------------------------
class CustomUserManager(BaseUserManager):
    """Manager that handles creating regular users and superusers."""

    def create_user(self, username, email, password=None, **extra_fields):
        """Create and save a regular user with hashed password."""
        if not email:
            raise ValueError('Email is required')
        if not username:
            raise ValueError('Username is required')

        email = self.normalize_email(email)
        user = self.model(username=username, email=email, **extra_fields)
        # set_password() hashes the password using Django's PBKDF2 algorithm
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, username, email, password=None, **extra_fields):
        """Create a superuser with admin privileges."""
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('is_active', True)
        return self.create_user(username, email, password, **extra_fields)


# ------------------------------------------------------------------
# Custom User Model
# ------------------------------------------------------------------
class User(AbstractBaseUser, PermissionsMixin):
    """
    Custom User model extending Django's AbstractBaseUser.
    
    Fields required by the assignment:
      - first_name, last_name, email, username, password
    
    We use AbstractBaseUser so passwords are automatically hashed
    by Django's authentication system.
    """

    first_name = models.CharField(max_length=50)
    last_name  = models.CharField(max_length=50)
    email      = models.EmailField(unique=True)
    username   = models.CharField(max_length=50, unique=True)

    # AbstractBaseUser already provides the 'password' field with hashing support.
    # We do NOT redefine it here.

    # Required fields for Django admin to work properly
    is_active    = models.BooleanField(default=True)
    is_staff     = models.BooleanField(default=False)
    date_joined  = models.DateTimeField(auto_now_add=True)

    objects = CustomUserManager()

    # Tell Django to use 'username' as the login identifier
    USERNAME_FIELD  = 'username'
    REQUIRED_FIELDS = ['email', 'first_name', 'last_name']

    class Meta:
        app_label = 'users_app'
        verbose_name = 'User'
        verbose_name_plural = 'Users'

    def __str__(self):
        return f"{self.username} ({self.email})"

    def get_full_name(self):
        return f"{self.first_name} {self.last_name}"


# ------------------------------------------------------------------
# Post Model
# ------------------------------------------------------------------
class Post(models.Model):
    """
    Post model. Each post belongs to one User.

    FOREIGN KEY NOTE:
      `db_constraint=False` tells Django NOT to create a database-level
      FOREIGN KEY constraint. The relationship is handled purely in Python/Django.
      This is the correct way to implement "model-level FK, not DB-level FK".
    """

    # ForeignKey with db_constraint=False = model-level only, no DB constraint
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        db_constraint=False,   # <-- KEY: no database-level foreign key constraint
        related_name='posts',
        help_text="The user who created this post (model-level FK only, no DB constraint)"
    )
    text       = models.TextField(help_text="Content of the post")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        app_label = 'users_app'
        verbose_name = 'Post'
        verbose_name_plural = 'Posts'
        ordering = ['-created_at']   # newest posts first

    def __str__(self):
        # Show a short preview of the post text
        preview = self.text[:40] + '...' if len(self.text) > 40 else self.text
        return f"Post by {self.user.username}: {preview}"
