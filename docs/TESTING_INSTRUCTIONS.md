# Testing Instructions

## Manual API Testing

Use Postman or any API client to test endpoints.

## Getting Admin Access Token

Before testing admin endpoints, you need to get an admin access token.

### Admin Credentials (Created by seed_admin)
- **Username**: `admin`
- **Password**: `Admin@1234`
- **Email**: `admin@example.com`

### Step 1: Login as Admin
Endpoint: `POST /api/auth/login/`

Request body:
```json
{
  "username": "admin",
  "password": "Admin@1234"
}
```

Expected response:
```json
{
  "access": "<jwt_access_token>",
  "refresh": "<jwt_refresh_token>",
  "user": {
    "id": 1,
    "username": "admin",
    "email": "admin@example.com"
  }
}
```

### Step 2: Copy Access Token

Copy the `access` token from the response. This is your **admin_access_token** used in all admin endpoints below.

### Step 3: Use in Postman

In Postman:
1. Go to the **Authorization** tab
2. Select **Bearer Token** from the dropdown
3. Paste the access token in the **Token** field
4. Now use this for all admin API calls

### Admin Permissions Included
- `user_create`, `user_view`, `user_update`, `user_delete`
- `role_create`, `role_view`, `role_update`, `role_delete`
- `permission_create`, `permission_view`, `permission_update`, `permission_delete`

---

### 1. Register a new user
Endpoint: `POST /api/auth/register/`

Request body:
```json
{
  "username": "john",
  "email": "john@example.com",
  "password": "Password@123",
  "confirm_password": "Password@123",
  "first_name": "John",
  "last_name": "Doe"
}
```

Expected response:
```json
{
  "message": "User registered successfully"
}
```

Validation scenarios:
- Missing field returns 400 with details
- Passwords mismatch returns 400 with `confirm_password` error
- Weak password returns 400 with password strength error
- Duplicate username or email returns 400

### 2. Login
Endpoint: `POST /api/auth/login/`

Request body:
```json
{
  "username": "john",
  "password": "Password@123"
}
```

Expected response:
```json
{
  "access": "jwt_access_token",
  "refresh": "jwt_refresh_token",
  "user": {
    "id": 1,
    "username": "john",
    "email": "john@example.com"
  }
}
```

Validation scenarios:
- Invalid credentials returns 400
- Disabled user returns 400

### 3. Refresh access token
Endpoint: `POST /api/auth/token/refresh/`

Request body:
```json
{
  "refresh": "refresh_token"
}
```

Expected response:
```json
{
  "access": "new_access_token"
}
```

### 4. Logout
Endpoint: `POST /api/auth/logout/`

Headers:
```
Authorization: Bearer <access_token>
```

Request body:
```json
{
  "refresh": "refresh_token"
}
```

Expected response:
```json
{
  "message": "Logged out successfully"
}
```

Validation scenarios:
- Missing refresh token returns 400
- Invalid refresh token returns 400

### 5. Forgot password
Endpoint: `POST /api/auth/forgot-password/`

Request body:
```json
{
  "email": "john@example.com"
}
```

Expected response:
```json
{
  "message": "Password reset token generated.",
  "reset_token": "token_here"
}
```

Validation scenarios:
- Unknown email returns 400

### 6. Reset password
Endpoint: `POST /api/auth/reset-password/`

Request body:
```json
{
  "token": "reset_token",
  "new_password": "NewPassword@123"
}
```

Expected response:
```json
{
  "message": "Password reset successfully."
}
```

Validation scenarios:
- Invalid or expired token returns 400
- Weak password returns 400

## Seed Data

Run `python manage.py seed_admin` to create an admin user with default role and permissions.

## Notes

- Use Bearer token authorization headers for protected endpoints.
- Ensure refresh tokens are blacklisted after logout.
- The root URL `/` now returns a JSON API landing response.
