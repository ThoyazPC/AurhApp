# auth_service

Django REST Framework authentication and authorization service with JWT and role-based access control.

## Features

- User registration, login, logout, change password, forgot/reset password
- JWT authentication with refresh token blacklist
- Role and permission management with RBAC
- Admin user CRUD with custom permission classes
- MySQL database configuration via environment variables
- Clean architecture with separate apps for authentication, users, roles, and permissions

## Project structure

- `auth_service/` - Django project package
- `authentication/` - auth workflow and password reset
- `users/` - custom user model and user management APIs
- `roles/` - role management and role assignment
- `permissions/` - permission management
- `core/` - shared utilities and permission handling
- `docs/` - documentation, API reference, installation and testing guides

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Copy `.env.example` to `.env` and update values.
3. Run migrations:
   ```bash
   python manage.py migrate
   ```
4. Seed admin role and permissions:
   ```bash
   python manage.py seed_admin
   ```
5. Start the server:
   ```bash
   python manage.py runserver
   ```

## Documentation

See the `docs/` folder for:
- API reference
- Installation guide
- Architecture overview
- Testing instructions
