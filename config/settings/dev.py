from .base import *  # noqa: F401,F403

# Security and database settings are loaded from .env in base.py.

# Email
MAILERS = {
    "default": {
        "BACKEND": "django.core.mail.backends.console.EmailBackend",
    },
}
