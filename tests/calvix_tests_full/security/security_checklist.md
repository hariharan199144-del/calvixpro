# Calvix Security Testing Checklist

- Passwords are hashed with bcrypt
- JWT secret key is not hardcoded
- Protected APIs require Authorization token
- Invalid tokens are rejected
- Duplicate email registration is blocked
- SQL injection attempts are rejected
- CORS is restricted in production
- Uploaded files are validated
