"""Check required production environment variables."""

import os

REQUIRED = [
    "DATABASE_URL",
    "SECRET_KEY",
    "ALGORITHM",
    "ACCESS_TOKEN_EXPIRE_MINUTES",
]

missing = [name for name in REQUIRED if not os.getenv(name)]

if missing:
    print("Missing environment variables:")
    for name in missing:
        print(f"- {name}")
    raise SystemExit(1)

print("All required production environment variables are present.")
