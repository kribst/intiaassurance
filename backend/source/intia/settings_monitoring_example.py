"""
Exemple de configuration pour le monitoring.
À intégrer dans settings.py ou créer un fichier settings_production.py
"""
import logging
import os
from pathlib import Path

# Base directory
BASE_DIR = Path(__file__).resolve().parent.parent

# ============================================
# CONFIGURATION DES LOGS
# ============================================

# Créer le dossier logs s'il n'existe pas
LOGS_DIR = os.path.join(BASE_DIR, 'logs')
os.makedirs(LOGS_DIR, exist_ok=True)

LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'formatters': {
        'verbose': {
            'format': '{levelname} {asctime} {module} {process:d} {thread:d} {message}',
            'style': '{',
        },
        'simple': {
            'format': '{levelname} {asctime} {message}',
            'style': '{',
        },
        'json': {
            'format': '{"level": "{levelname}", "time": "{asctime}", "module": "{module}", "message": "{message}"}',
            'style': '{',
        },
    },
    'filters': {
        'require_debug_false': {
            '()': 'django.utils.log.RequireDebugFalse',
        },
    },
    'handlers': {
        'console': {
            'level': 'INFO',
            'class': 'logging.StreamHandler',
            'formatter': 'simple',
        },
        'file': {
            'level': 'ERROR',
            'class': 'logging.handlers.RotatingFileHandler',
            'filename': os.path.join(LOGS_DIR, 'django_errors.log'),
            'maxBytes': 10 * 1024 * 1024,  # 10 MB
            'backupCount': 5,
            'formatter': 'verbose',
        },
        'file_info': {
            'level': 'INFO',
            'class': 'logging.handlers.RotatingFileHandler',
            'filename': os.path.join(LOGS_DIR, 'django_info.log'),
            'maxBytes': 10 * 1024 * 1024,  # 10 MB
            'backupCount': 5,
            'formatter': 'verbose',
        },
        'mail_admins': {
            'level': 'ERROR',
            'class': 'django.utils.log.AdminEmailHandler',
            'filters': ['require_debug_false'],
            'formatter': 'verbose',
        },
    },
    'root': {
        'handlers': ['console', 'file'],
        'level': 'INFO',
    },
    'loggers': {
        'django': {
            'handlers': ['console', 'file_info', 'file'],
            'level': 'INFO',
            'propagate': False,
        },
        'django.request': {
            'handlers': ['file', 'mail_admins'],
            'level': 'ERROR',
            'propagate': False,
        },
        'gestion': {
            'handlers': ['console', 'file_info', 'file'],
            'level': 'INFO',
            'propagate': False,
        },
    },
}

# ============================================
# CONFIGURATION SENTRY (Optionnel)
# ============================================

# Décommenter et configurer si vous utilisez Sentry
"""
import sentry_sdk
from sentry_sdk.integrations.django import DjangoIntegration
from sentry_sdk.integrations.logging import LoggingIntegration

# Configuration Sentry (uniquement en production)
if not DEBUG:
    sentry_sdk.init(
        dsn="https://votre-dsn@sentry.io/votre-projet",  # Remplacer par votre DSN
        integrations=[
            DjangoIntegration(
                transaction_style='url',
                middleware_spans=True,
                signals_spans=True,
            ),
            LoggingIntegration(
                level=logging.INFO,        # Capture info and above as breadcrumbs
                event_level=logging.ERROR  # Send errors as events
            ),
        ],
        # Performance monitoring
        traces_sample_rate=0.1,  # 10% des transactions
        # Profiling (nécessite plan payant)
        # profiles_sample_rate=0.1,
        
        # Environnement
        environment="production",  # ou "staging", "development"
        
        # Ne pas envoyer d'informations personnelles
        send_default_pii=False,
        
        # Filtres personnalisés
        before_send=lambda event, hint: None,  # Ajouter des filtres si nécessaire
        
        # Release tracking (optionnel)
        # release="intia-assurance@1.0.0",
    )
"""

# ============================================
# CONFIGURATION EMAIL POUR ALERTES
# ============================================

# Configuration pour l'envoi d'emails d'alerte
# À configurer selon votre infrastructure

ADMINS = [
    ('Admin INTIA', 'admin@intia-assurance.com'),
]

MANAGERS = ADMINS

# Configuration SMTP (exemple)
"""
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'votre-email@gmail.com'
EMAIL_HOST_PASSWORD = 'votre-mot-de-passe'
DEFAULT_FROM_EMAIL = 'INTIA ASSURANCE <noreply@intia-assurance.com>'
"""

# ============================================
# CONFIGURATION HEALTH CHECK
# ============================================

# Timeout pour les health checks (en secondes)
HEALTH_CHECK_TIMEOUT = 5

# Endpoints à vérifier dans le health check
HEALTH_CHECK_ENDPOINTS = [
    '/api/health/',
    '/api/health/db/',
    '/api/health/cache/',
]

# ============================================
# MÉTRIQUES DE PERFORMANCE
# ============================================

# Activer le middleware de performance (optionnel)
"""
MIDDLEWARE = [
    # ... autres middlewares
    'django.middleware.cache.UpdateCacheMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.cache.FetchFromCacheMiddleware',
    # ...
]
"""

# Configuration du cache pour les métriques
"""
CACHES = {
    'default': {
        'BACKEND': 'django.core.cache.backends.redis.RedisCache',
        'LOCATION': 'redis://127.0.0.1:6379/1',
    }
}
"""

