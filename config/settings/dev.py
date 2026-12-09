from .base import *  # noqa: F401,F403

# Development defaults; .env can override DEBUG when needed.
DEBUG = env.bool("DJANGO_DEBUG", default=env.bool("DEBUG", default=True))

# Email
MAILERS = {
    "default": {
        "BACKEND": "django.core.mail.backends.console.EmailBackend",
    },
}
