from .base import *  # noqa: F401,F403

# Security
DEBUG = False

if not SECRET_KEY:
    raise RuntimeError("SECRET_KEY must be set in production")

SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
