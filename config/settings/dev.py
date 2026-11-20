from pathlib import Path
from decouple import config , Csv
from .base import *

DEBUG = config("DEBUG",cast=bool , default = True)
ALLOWED_HOSTS += ["127.0.0.1" , "localhost"]

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": "wallboard",
        'USER' : 'postgres',
        'PASSWORD' : 'nima1383',
        'HOST' : 'localhost',
        'PORT' : '5432'
    }
}