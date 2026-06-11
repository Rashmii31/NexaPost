"""
Forms for users_app.

Contains:
  1. UserRegistrationForm  - Form to register a new user
  2. UserLoginForm         - Form to log in
  3. PostForm              - Form for authenticated users to create posts
"""

from django import forms
from django.contrib.auth import authenticate
from .models import User, Post


# ------------------------------------------------------------------
# User Registration Form
# ------------------------------------------------------------------
class UserRegistrationForm(forms.ModelForm):
    """
    Form for creating a new user account.
    We add a 'confirm_password' field manually for validation.
    """

    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'nexapost-input form-control',
            'placeholder': 'Enter password',
        }),
        min_length=6,
        help_text="Password must be at least 6 characters."
    )
    confirm_password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'nexapost-input form-control',
            'placeholder': 'Confirm password',
        }),
        label="Confirm Password"
    )

    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'username', 'email', 'password']
        widgets = {
            'first_name': forms.TextInput(attrs={
                'class': 'nexapost-input form-control',
                'placeholder': 'First Name',
            }),
            'last_name': forms.TextInput(attrs={
                'class': 'nexapost-input form-control',
                'placeholder': 'Last Name',
            }),
            'username': forms.TextInput(attrs={
                'class': 'nexapost-input form-control',
                'placeholder': 'Username',
            }),
            'email': forms.EmailInput(attrs={
                'class': 'nexapost-input form-control',
                'placeholder': 'Email Address',
            }),
        }

    def clean_email(self):
        """Check that the email is not already registered."""
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError("An account with this email already exists.")
        return email

    def clean_username(self):
        """Check that the username is not already taken."""
        username = self.cleaned_data.get('username')
        if User.objects.filter(username=username).exists():
            raise forms.ValidationError("This username is already taken.")
        return username

    def clean(self):
        """Make sure both passwords match."""
        cleaned_data = super().clean()
        password         = cleaned_data.get('password')
        confirm_password = cleaned_data.get('confirm_password')
        if password and confirm_password and password != confirm_password:
            raise forms.ValidationError("Passwords do not match.")
        return cleaned_data

    def save(self, commit=True):
        """Override save to hash the password properly."""
        user = super().save(commit=False)
        # Use set_password() so Django hashes the password
        user.set_password(self.cleaned_data['password'])
        if commit:
            user.save()
        return user


# ------------------------------------------------------------------
# Login Form
# ------------------------------------------------------------------
class UserLoginForm(forms.Form):
    """Simple login form with username and password."""

    username = forms.CharField(
        max_length=50,
        widget=forms.TextInput(attrs={
            'class': 'nexapost-input form-control',
            'placeholder': 'Username',
        })
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'nexapost-input form-control',
            'placeholder': 'Password',
        })
    )

    def clean(self):
        """Authenticate the user credentials."""
        cleaned_data = super().clean()
        username = cleaned_data.get('username')
        password = cleaned_data.get('password')

        if username and password:
            user = authenticate(username=username, password=password)
            if user is None:
                raise forms.ValidationError("Invalid username or password.")
            if not user.is_active:
                raise forms.ValidationError("This account has been disabled.")
            # Store authenticated user so view can access it
            self.authenticated_user = user
        return cleaned_data


# ------------------------------------------------------------------
# Post Creation Form
# ------------------------------------------------------------------
class PostForm(forms.ModelForm):
    """
    Form for an authenticated user to create a post.
    We only show the 'text' field; 'user' is set automatically in the view.
    """

    class Meta:
        model = Post
        fields = ['text']
        widgets = {
            'text': forms.Textarea(attrs={
                'class': 'nexapost-input form-control',
                'placeholder': 'Share your thoughts, ideas, or story...',
                'rows': 7,
            })
        }
        labels = {
            'text': 'Post Content',
        }

    def clean_text(self):
        """Basic validation: post text must not be empty or just whitespace."""
        text = self.cleaned_data.get('text', '').strip()
        if not text:
            raise forms.ValidationError("Post content cannot be empty.")
        if len(text) < 5:
            raise forms.ValidationError("Post must be at least 5 characters long.")
        return text
