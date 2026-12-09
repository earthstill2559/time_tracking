from .prod import *  # noqa: F401,F403

# Staging keeps production security settings; only test-safe differences go here.

# Email: print to logs instead of sending to real users.
EMAIL_BACKEND = env("EMAIL_BACKEND", default="django.core.mail.backends.console.EmailBackend")

# Logging
LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "handlers": {
        "console": {
            "class": "logging.StreamHandler",
        },
    },
    "root": {
        "handlers": ["console"],
        "level": env("DJANGO_LOG_LEVEL", default="DEBUG"),
    },
}
