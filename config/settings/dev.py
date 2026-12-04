from .base import *  # noqa: F401,F403

# Security
DEBUG = True

SECRET_KEY = SECRET_KEY or "django-insecure-cs!3)!^!uc^$h+c%9nx%fwa-e(w_h@ie5lhg)t&-n!&bf)ycfu"

ALLOWED_HOSTS = ["localhost", "127.0.0.1"]

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    },
}

# Email
MAILERS = {
    "default": {
        "BACKEND": "django.core.mail.backends.console.EmailBackend",
    },
}
