# Installation Guide

## Prerequisites

- Python 3.13.14
- MySQL 8.0.46
- Virtual environment tool (`venv`)

## Setup Steps

1. Create and activate your virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # Linux/macOS
   venv\Scripts\activate    # Windows
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Copy the environment file:
   ```bash
   copy .env.example .env
   ```

4. Update `.env` with real values:
   - `SECRET_KEY`
   - `DB_NAME`
   - `DB_USER`
   - `DB_PASSWORD`
   - `DB_HOST`
   - `DB_PORT`

5. Create the database if it does not exist:
   ```bash
   python create_db.py
   ```

6. Apply database migrations:
   ```bash
   python manage.py migrate
   ```

7. Seed admin and permissions:
   ```bash
   python manage.py seed_admin
   ```

8. Run the application:
   ```bash
   python manage.py runserver
   ```

## What changed during setup

- Added `PyMySQL` support in `auth_service/__init__.py` so Django can connect to MySQL without `mysqlclient`.
- Added a root API landing page at `/` in `core/views.py` and `auth_service/urls.py`.
- Created the missing `users` migration after custom user model changes, then applied it.
- Added database initialization helper via `create_db.py` for `auth_db` when the database did not exist.
- Fixed admin `UserAdmin` duplicate `email` field issue in `users/admin.py`.

## Notes

- The app uses MySQL via `PyMySQL`.
- Use `python create_db.py` to create the database before migrations if needed.
- Set `DEBUG=False` for production.
- Use HTTPS and secure credentials in production.
