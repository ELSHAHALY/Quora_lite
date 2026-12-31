# Quora Lite

Quora Lite is a lightweight Django discussion application for creating posts,
joining discussions, and managing user accounts.

## Features

- User registration, login, and logout
- Create, read, update, and delete posts
- Add comments to posts
- Restrict post editing and deletion to the post author
- Django admin interface

## Tech Stack

- Django 6.1
- PostgreSQL
- HTML templates and static assets

## Requirements

- Python 3.12 or newer
- PostgreSQL 13 or newer
- `pip` and `venv`

## Local Setup

1. Clone the repository and enter the project directory:

   ```bash
   git clone https://github.com/ELSHAHALY/Quora_lite.git
   cd Quora_lite
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv venv
   source venv/bin/activate
   ```

   On Windows, activate it with:

   ```powershell
   venv\Scripts\activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Create a PostgreSQL database named `quora_clone_db`:

   ```sql
   CREATE DATABASE quora_clone_db;
   ```

   Update the database settings in `config/settings.py` if your PostgreSQL
   username, password, host, or port differs from the current local setup.

5. Apply database migrations:

   ```bash
   python manage.py migrate
   ```

6. Create an administrator account:

   ```bash
   python manage.py createsuperuser
   ```

7. Start the development server:

   ```bash
   python manage.py runserver
   ```

Open `http://127.0.0.1:8000/` to use the application and
`http://127.0.0.1:8000/admin/` to access the Django admin.

## Application Routes

| Route | Purpose |
| --- | --- |
| `/` | View recent posts |
| `/posts/new/` | Create a post |
| `/posts/<id>/` | View a post and its comments |
| `/posts/<id>/edit/` | Edit a post |
| `/posts/<id>/delete/` | Delete a post |
| `/users/register/` | Register a new account |
| `/users/login/` | Sign in |
| `/users/logout/` | Sign out |

## Project Structure

```text
config/       Django project settings and root URL configuration
posts/        Post models, views, forms, URLs, migrations, and templates
comments/     Comment models and comment forms
users/        Registration and authentication views and templates
templates/    Shared base and home templates
static/       Static files
```

## Running Tests

```bash
python manage.py test
```
