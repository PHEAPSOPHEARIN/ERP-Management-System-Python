"""
Settings package for ERP backend.
Automatically loads the appropriate settings module based on environment.
"""
import os

# Determine which settings to use based on DJANGO_ENV
env = os.getenv('DJANGO_ENV', 'development')

if env == 'production':
    from .production import *
elif env == 'testing':
    from .testing import *
else:
    from .development import *
