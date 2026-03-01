# config/settings.py - VERSIÓN PARA PRODUCCIÓN
import os
from pathlib import Path
import dj_database_url  # Necesitarás instalar: pip install dj-database-url

BASE_DIR = Path(__file__).resolve().parent.parent

# ⚠️ IMPORTANTE: Usar variable de entorno para SECRET_KEY
SECRET_KEY = os.environ.get('DJANGO_SECRET_KEY', 'clave-segura-para-desarrollo')

# ⚠️ DEBUG debe ser False en producción
DEBUG = os.environ.get('DJANGO_DEBUG', 'False') == 'True'

# ⚠️ Hosts permitidos (el de PythonAnywhere)
ALLOWED_HOSTS = [
    'localhost',
    '127.0.0.1',
    'tuusuario.pythonanywhere.com',  # CAMBIA "tuusuario" por tu usuario real
]

# Application definition
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'tasks',  # Tu app
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',  # 👈 AÑADE ESTO PARA ARCHIVOS ESTÁTICOS
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
]

ROOT_URLCONF = 'config.urls'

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

WSGI_APPLICATION = 'config.wsgi.application'

# 📦 Base de datos - SQLite funciona en PythonAnywhere
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# Si quieres usar PostgreSQL más adelante:
# DATABASES = {
#     'default': dj_database_url.config(
#         default='sqlite:///' + str(BASE_DIR / 'db.sqlite3'),
#         conn_max_age=600
#     )
# }

# Validación de contraseñas (igual que antes)
AUTH_PASSWORD_VALIDATORS = [...]

# 🌍 Internacionalización
LANGUAGE_CODE = 'es-es'
TIME_ZONE = 'America/Argentina/Buenos_Aires'
USE_I18N = True
USE_TZ = True

# 📁 Archivos estáticos - CONFIGURACIÓN CRÍTICA PARA PRODUCCIÓN
STATIC_URL = '/static/'
STATICFILES_DIRS = [BASE_DIR / 'static']  # Tus archivos estáticos en desarrollo
STATIC_ROOT = BASE_DIR / 'staticfiles'    # Donde se recopilarán para producción

# 📦 WhiteNoise para servir archivos estáticos
STATICFILES_STORAGE = 'whitenoise.storage.CompressedManifestStaticFilesStorage'

# 📁 Archivos media
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

# 🔐 Login URLs
LOGIN_URL = '/accounts/login/'
LOGIN_REDIRECT_URL = '/'
LOGOUT_REDIRECT_URL = '/accounts/login/'

# ⚠️ Seguridad adicional (recomendado para producción)
if not DEBUG:
    SESSION_COOKIE_SECURE = True
    CSRF_COOKIE_SECURE = True
    SECURE_SSL_REDIRECT = True