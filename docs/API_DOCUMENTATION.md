# API Documentation

## Authentication

### Register
POST `/api/auth/register/`

Request:
```
{
  "username": "john",
  "email": "john@example.com",
  "password": "Password@123",
  "confirm_password": "Password@123",
  "first_name": "John",
  "last_name": "Doe"
}
```

Response:
```
{
  "message": "User registered successfully"
}
```

### Login
POST `/api/auth/login/`

Request:
```
{
  "username": "john",
  "password": "Password@123"
}
```

Response:
```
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

### Token Refresh
POST `/api/auth/token/refresh/`

Request:
```
{
  "refresh": "refresh_token"
}
```

Response:
```
{
  "access": "new_access_token"
}
```

### Logout
POST `/api/auth/logout/`

Request:
```
{
  "refresh": "refresh_token"
}
```

Response:
```
{
  "message": "Logged out successfully"
}
```

### Change Password
POST `/api/auth/change-password/`

Headers:
```
Authorization: Bearer <access_token>
```

Request:
```
{
  "old_password": "Password@123",
  "new_password": "NewPassword@123"
}
```

### Forgot Password
POST `/api/auth/forgot-password/`

Request:
```
{
  "email": "john@example.com"
}
```

Response:
```
{
  "message": "Password reset token generated.",
  "reset_token": "token_here"
}
```

### Reset Password
POST `/api/auth/reset-password/`

Request:
```
{
  "token": "reset_token",
  "new_password": "NewPassword@123"
}
```

### Profile
GET `/api/auth/profile/`

Headers:
```
Authorization: Bearer <access_token>
```

Response:
```
{
  "id": 1,
  "username": "john",
  "email": "john@example.com",
  "first_name": "John",
  "last_name": "Doe"
}
```

### Update Profile
PUT `/api/auth/profile/`

Headers:
```
Authorization: Bearer <access_token>
```

Request:
```
{
  "first_name": "John Updated",
  "last_name": "Doe Updated"
}
```

## Roles

### Create Role
POST `/api/roles/`

### List Roles
GET `/api/roles/`

### Get/Update/Delete Role
`/api/roles/<id>/`

### Assign Permission to Role
POST `/api/roles/assign-permission/`

Request:
```
{
  "role_id": 1,
  "permission_id": 3
}
```

## Permissions

### Create Permission
POST `/api/permissions/`

### List Permissions
GET `/api/permissions/`

### Get/Update/Delete Permission
`/api/permissions/<id>/`

## Users

### List Users
GET `/api/users/`

### User Details / Update / Delete
`/api/users/<id>/`

### Assign Role to User
POST `/api/users/assign-role/`

Request:
```
{
  "user_id": 2,
  "role_id": 1
}
```
