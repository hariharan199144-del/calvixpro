# Calvix API Documentation

Base URL:

```text
http://127.0.0.1:8000
```

## Authentication APIs

### POST /auth/register
Creates a new user.

Request:
```json
{
  "full_name": "Hari Haran",
  "email": "hari@example.com",
  "password": "Password123"
}
```

Response:
```json
{
  "id": 1,
  "full_name": "Hari Haran",
  "email": "hari@example.com",
  "is_active": true
}
```

### POST /auth/login
Logs in user and returns JWT token.

OAuth2 form fields:
- username: email
- password: user password

Response:
```json
{
  "access_token": "jwt_token_here",
  "token_type": "bearer"
}
```

### GET /auth/me
Returns currently logged-in user.

Requires JWT authorization.

## Health Profile APIs

### POST /health-profile/
Creates or updates user health profile.

### GET /health-profile/
Returns current user's health profile.

## Food APIs

### GET /foods/
Returns list of foods.

### GET /foods/search?name=banana
Searches food by name.

### GET /foods/{food_id}
Returns food detail.
