# NexaPost

A full-stack web application built with Django that combines a blogging platform with a product catalog.

I built this project to experiment with multiple databases in Django. Instead of throwing everything into one database, user accounts and blog posts live in their own database, while the product catalog sits in a completely separate one. It keeps the architecture clean and isolates the domain data.

## What it does

* **Dual Database Setup**: Uses a custom database router. `users_db.sqlite3` handles users and blog posts, while `products_db.sqlite3` is strictly for products.
* **Authentication**: Basic but secure auth using Django's built-in PBKDF2 hashing. Protects post creation and viewing the product catalog.
* **Loose Coupling**: The foreign key between Posts and Users exists at the ORM level but doesn't enforce a database-level constraint (`db_constraint=False`), which is pretty handy when you're scaling across different databases or services.
* **Modern UI**: Fully custom dark mode interface using glassmorphism and Bootstrap 5. 

## Getting Started

### Prerequisites
You just need Python 3.x installed.

### Setup

1. Clone the repo
2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```
3. Install the dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Apply the migrations. Since we're using two databases, you have to run migrations for both:
   ```bash
   python manage.py migrate
   python manage.py migrate --database=products_db
   ```
5. Create a superuser so you can access the admin panel:
   ```bash
   python manage.py createsuperuser
   ```
6. Fire up the development server:
   ```bash
   python manage.py runserver
   ```
7. Head over to `http://127.0.0.1:8000/` in your browser.

## Adding Products

Because the products table is entirely separate, the easiest way to populate the catalog is through the Django Admin panel:
1. Log in to `http://127.0.0.1:8000/admin/` using your superuser account.
2. Go to the Products section and add a few items. They will show up on the main `/products/` page for logged-in users.
