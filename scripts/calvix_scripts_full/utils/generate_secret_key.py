"""Generate a secure SECRET_KEY for Calvix .env files."""

import secrets

print(secrets.token_urlsafe(64))
