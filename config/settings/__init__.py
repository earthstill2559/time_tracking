"""Select development settings by default when using ``config.settings``.

Set DJANGO_ENV=staging or DJANGO_ENV=production to select those settings through this package.
The explicit modules ``config.settings.dev``, ``config.settings.staging`` and
``config.settings.prod`` also work.
"""

import os as _os
from pathlib import Path as _Path
import environ as _environ

_environ.Env.read_env(_Path(__file__).resolve().parents[2] / ".env")
_environment = _os.getenv("DJANGO_ENV", "development").strip().lower()
if _environment in {"dev", "development"}:
    from .dev import *  # noqa: F401,F403
elif _environment in {"stage", "staging"}:
    from .staging import *  # noqa: F401,F403
elif _environment in {"prod", "production"}:
    from .prod import *  # noqa: F401,F403
else:
    raise ValueError("DJANGO_ENV must be 'development', 'staging' or 'production'")
