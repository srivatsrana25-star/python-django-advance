"""
Django settings for myproject project.

Topics covered in this file:
- Assessment 1, Q1: Register 'myapp' in INSTALLED_APPS.
- Assessment 1, Q3: Configure ALLOWED_HOSTS and DEBUG environment flags.
- Assessment 4, Q1: Configure template directory (BASE_DIR / 'templates').
- Assessment 4, Q3: Configure STATIC_URL, STATICFILES_DIRS, and STATIC_ROOT.
- Assessment 5, Q4: Configure LOGIN_URL, LOGIN_REDIRECT_URL, and LOGOUT_REDIRECT_URL.
"""

import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

# SECURITY WARNING: Keep the secret key used in production secret!
# Set DJANGO_SECRET_KEY in your production environment.
SECRET_KEY = os.environ.get(
    'DJANGO_SECRET_KEY',
    'django-insecure-change-this-key-in-production-assessment-dev-only',
)

# ---------------------------------------------------------------------------
# Assessment 1 - Question 3: Environment Settings & Security Flags
# ---------------------------------------------------------------------------
# Reads DEBUG from the environment (defaults to True for local development).
# Set DJANGO_DEBUG=False in production.
DEBUG = os.environ.get('DJANGO_DEBUG', 'True').lower() == 'true'

# Configure allowed hosts for both local development and production.
# Override via comma-separated DJANGO_ALLOWED_HOSTS env variable in production.
_env_hosts = os.environ.get('DJANGO_ALLOWED_HOSTS', '')
ALLOWED_HOSTS = (
    [host.strip() for host in _env_hosts.split(',') if host.strip()]
    if _env_hosts
    else [
        'localhost',
        '127.0.0.1',
        'example.com',        # Replace with your production domain
        'www.example.com',    # Replace with your production subdomain
    ]
)

# ---------------------------------------------------------------------------
# Assessment 1 - Question 1: Application Registration
# ---------------------------------------------------------------------------
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    # Custom app registered for the assessment
    'myapp',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'myproject.urls'

# ---------------------------------------------------------------------------
# Assessment 4 - Question 1: Template Configuration
# ---------------------------------------------------------------------------
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'myproject.wsgi.application'

# Database (SQLite by default for local assessment setup)
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# Password validation
AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]

# Internationalization
LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'UTC'
USE_I18N = True
USE_TZ = True

# ---------------------------------------------------------------------------
# Assessment 4 - Question 3: Static File Directory Pathways
# ---------------------------------------------------------------------------
STATIC_URL = 'static/'
STATICFILES_DIRS = [
    BASE_DIR / 'static',
]
STATIC_ROOT = BASE_DIR / 'staticfiles'

# Default primary key field type
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# ---------------------------------------------------------------------------
# Assessment 5 - Question 4: Authentication Redirect Settings
# ---------------------------------------------------------------------------
LOGIN_URL = 'login'
LOGIN_REDIRECT_URL = 'myapp:book_list_cbv'
LOGOUT_REDIRECT_URL = 'myapp:home'

# Additional hardening flags applied automatically when DEBUG is False
if not DEBUG:
    SESSION_COOKIE_SECURE = True
    CSRF_COOKIE_SECURE = True
    SECURE_CONTENT_TYPE_NOSNIFF = True
    X_FRAME_OPTIONS = 'DENY'
    SECURE_HSTS_SECONDS = 31536000
    SECURE_HSTS_INCLUDE_SUBDOMAINS = True
    SECURE_HSTS_PRELOAD = True
