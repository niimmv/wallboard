import os
env = os.getenv("DJANGO_ENV", "DEV").lower()

if env == "prod" :
    from .prod import *
if env == "dev" :
    from .dev import *