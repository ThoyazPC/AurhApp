# Architecture Overview

This project uses a modular Django architecture with separate apps for core features.

## Apps

- `authentication`: handles user registration, login, token management, password resets, and profile operations.
- `users`: defines the custom `User` model, supports user listing, detail, update, deletion, and role assignment.
- `roles`: manages `Role`, `UserRole`, `RolePermission`, and RBAC role APIs.
- `permissions`: stores permission definitions and exposes permission management endpoints.
- `core`: contains shared utilities and custom permission helpers.

## Security

- JWT authentication is implemented with `rest_framework_simplejwt`.
- Refresh token blacklist is enabled via `rest_framework_simplejwt.token_blacklist`.
- Password validation follows strong rules, including uppercase, lowercase, digit, and special characters.
- Configuration values are read from `.env`.

## Request Flow

1. User registers or logs in.
2. Access and refresh tokens are issued.
3. Protected endpoints require `Bearer <token>`.
4. Permission checks happen in `core.permissions.HasPermission`.
5. Roles and permissions determine access to admin endpoints.
