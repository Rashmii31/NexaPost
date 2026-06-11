"""
Views for users_app.

Handles:
  - Home page
  - About Project page
  - User Registration
  - User Login
  - User Logout
  - Post creation (login required)
  - Posts list (login required)
"""

from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .forms import UserRegistrationForm, UserLoginForm, PostForm
from .models import Post


# ------------------------------------------------------------------
# Home Page
# ------------------------------------------------------------------
def home_view(request):
    """
    Landing page. Shows a welcome message with links to login/register.
    If user is already logged in, show a different message.
    """
    return render(request, 'users_app/home.html')


# ------------------------------------------------------------------
# About Project Page
# ------------------------------------------------------------------
def about_view(request):
    """
    About Project page. Displays technical details, DB architecture,
    feature descriptions, and the tech stack.
    """
    return render(request, 'users_app/about.html')


# ------------------------------------------------------------------
# Register View
# ------------------------------------------------------------------
def register_view(request):
    """
    Handles user registration.
    GET  - Show empty registration form.
    POST - Validate form, create user, log them in, redirect to posts.
    """
    # If user is already logged in, redirect them away
    if request.user.is_authenticated:
        return redirect('posts_list')

    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            # Automatically log the user in after registration
            login(request, user)
            messages.success(request, f"Welcome {user.first_name}! Your account has been created.")
            return redirect('posts_list')
        else:
            messages.error(request, "Please fix the errors below.")
    else:
        form = UserRegistrationForm()

    return render(request, 'users_app/register.html', {'form': form})


# ------------------------------------------------------------------
# Login View
# ------------------------------------------------------------------
def login_view(request):
    """
    Handles user login.
    GET  - Show empty login form.
    POST - Validate credentials, log user in, redirect to posts.
    """
    # If already logged in, redirect
    if request.user.is_authenticated:
        return redirect('posts_list')

    if request.method == 'POST':
        form = UserLoginForm(request.POST)
        if form.is_valid():
            # The form already authenticated the user in its clean() method
            user = form.authenticated_user
            login(request, user)
            messages.success(request, f"Welcome back, {user.first_name}!")
            # If there's a 'next' parameter in URL, redirect there after login
            next_url = request.GET.get('next', 'posts_list')
            return redirect(next_url)
        else:
            messages.error(request, "Invalid username or password.")
    else:
        form = UserLoginForm()

    return render(request, 'users_app/login.html', {'form': form})


# ------------------------------------------------------------------
# Logout View
# ------------------------------------------------------------------
def logout_view(request):
    """Log the user out and redirect to home page."""
    logout(request)
    messages.info(request, "You have been logged out successfully.")
    return redirect('home')


# ------------------------------------------------------------------
# Create Post View (login required)
# ------------------------------------------------------------------
@login_required(login_url='/login/')
def create_post_view(request):
    """
    Allows an authenticated user to create a new post.
    GET  - Show empty PostForm.
    POST - Validate, save post with current user, redirect to posts list.
    
    @login_required ensures only logged-in users can access this view.
    """
    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            # Don't save to DB yet — we need to set the user first
            post = form.save(commit=False)
            post.user = request.user   # assign the logged-in user
            post.save()
            messages.success(request, "Your post has been created successfully!")
            return redirect('posts_list')
        else:
            messages.error(request, "Please fix the errors below.")
    else:
        form = PostForm()

    return render(request, 'users_app/create_post.html', {'form': form})


# ------------------------------------------------------------------
# Posts List View (login required)
# ------------------------------------------------------------------
@login_required(login_url='/login/')
def posts_list_view(request):
    """
    Shows all posts made by the currently logged-in user.
    Only authenticated users can view this page.
    """
    # Fetch all posts from all users
    posts = Post.objects.all().order_by('-created_at')
    return render(request, 'users_app/posts_list.html', {'posts': posts})
