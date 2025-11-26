# Méthode de Monitoring - INTIA ASSURANCE

## 📋 Table des matières

1. [Vue d'ensemble](#vue-densemble)
2. [Objectifs du monitoring](#objectifs-du-monitoring)
3. [Niveaux de monitoring](#niveaux-de-monitoring)
4. [Outils recommandés](#outils-recommandés)
5. [Configuration du monitoring](#configuration-du-monitoring)
6. [Alertes et notifications](#alertes-et-notifications)
7. [Dashboard et rapports](#dashboard-et-rapports)
8. [Plan d'action en cas d'incident](#plan-daction-en-cas-dincident)

---

## 1. Vue d'ensemble

Le monitoring permet de s'assurer que la plateforme INTIA ASSURANCE est **toujours accessible** et **performante** pour les utilisateurs. Il couvre :

- ✅ **Disponibilité** : La plateforme est-elle en ligne ?
- ✅ **Performance** : Les temps de réponse sont-ils acceptables ?
- ✅ **Santé de l'application** : L'application fonctionne-t-elle correctement ?
- ✅ **Base de données** : La connexion DB est-elle stable ?
- ✅ **Ressources système** : CPU, RAM, disque sont-ils suffisants ?
- ✅ **Erreurs** : Y a-t-il des erreurs critiques ?

---

## 2. Objectifs du monitoring

### 2.1 Objectifs principaux

| Métrique | Objectif | Seuil d'alerte |
|----------|----------|----------------|
| **Uptime** | 99.9% (≈ 8h45 d'indisponibilité/an) | < 99.5% |
| **Temps de réponse API** | < 500ms (moyenne) | > 2s |
| **Temps de réponse page** | < 2s | > 5s |
| **Taux d'erreur HTTP** | < 0.1% | > 1% |
| **Erreurs 5xx** | 0 | > 0 |
| **Utilisation CPU** | < 70% | > 85% |
| **Utilisation RAM** | < 80% | > 90% |
| **Espace disque** | > 20% libre | < 10% libre |

### 2.2 Points de contrôle critiques

1. **Page d'accueil** : `https://votre-domaine.com/`
2. **Page de login** : `https://votre-domaine.com/accounts/login/`
3. **API Health Check** : `https://votre-domaine.com/api/health/`
4. **API Clients** : `https://votre-domaine.com/api/clients/`
5. **API Authentification** : `https://votre-domaine.com/api/auth/login/`

---

## 3. Niveaux de monitoring

### 3.1 Niveau 1 : Monitoring externe (Uptime)

**Objectif** : Vérifier depuis l'extérieur que la plateforme est accessible.

**Fréquence** : Toutes les 1-5 minutes

**Méthodes** :

- Vérification HTTP/HTTPS
- Vérification DNS
- Vérification SSL/TLS

**Avantages** :
- ✅ Détection même si le serveur est complètement down
- ✅ Monitoring depuis plusieurs emplacements géographiques
- ✅ Indépendant de l'infrastructure interne

### 3.2 Niveau 2 : Monitoring applicatif (Health Checks)

**Objectif** : Vérifier que l'application Django fonctionne correctement.

**Fréquence** : Toutes les 30 secondes - 1 minute

**Endpoints à créer** :
- `/api/health/` : Vérification basique (serveur répond)
- `/api/health/db/` : Vérification de la connexion DB
- `/api/health/cache/` : Vérification du cache (si utilisé)

**Métriques** :
- Temps de réponse
- Statut de la base de données
- Utilisation mémoire
- Nombre de requêtes actives

### 3.3 Niveau 3 : Monitoring système

**Objectif** : Surveiller les ressources du serveur.

**Fréquence** : Toutes les 1-5 minutes

**Métriques** :
- CPU usage
- RAM usage
- Disk usage
- Network I/O
- Processus (Gunicorn, Nginx, PostgreSQL)

**Outils** :
- Prometheus + Grafana
- Datadog
- New Relic
- CloudWatch (si AWS)

### 3.4 Niveau 4 : Monitoring des logs

**Objectif** : Détecter les erreurs et anomalies.

**Fréquence** : En temps réel

**Types de logs** :
- Logs d'application (Django)
- Logs d'erreur (500, exceptions)
- Logs d'accès (Nginx)
- Logs de base de données

**Outils** :
- Sentry (erreurs Python)
- ELK Stack (Elasticsearch, Logstash, Kibana)
- Papertrail
- CloudWatch Logs

---

## 4. Outils recommandés

### 4.1 Monitoring externe (Uptime)

#### Option 1 : UptimeRobot (Gratuit jusqu'à 50 monitors)

**Avantages** :
- ✅ Gratuit pour usage basique
- ✅ Monitoring toutes les 5 minutes
- ✅ Alertes par email/SMS
- ✅ Historique et statistiques

**Configuration** :
1. Créer un compte sur https://uptimerobot.com
2. Ajouter un monitor HTTP(s)
3. URL : `https://votre-domaine.com/`
4. Intervalle : 5 minutes
5. Alertes : Email + SMS (optionnel)

#### Option 2 : Pingdom (Payant, plus avancé)

**Avantages** :
- ✅ Monitoring toutes les 1 minute
- ✅ Monitoring depuis plusieurs emplacements
- ✅ Rapports détaillés
- ✅ Transaction monitoring

#### Option 3 : StatusCake (Gratuit jusqu'à 10 tests)

**Avantages** :
- ✅ Gratuit
- ✅ Monitoring toutes les 5 minutes
- ✅ Alertes multiples

### 4.2 Monitoring applicatif

#### Option 1 : Health Check Endpoint (Django)

Créer un endpoint `/api/health/` qui vérifie :
- Serveur répond
- Base de données accessible
- Cache fonctionne (si utilisé)

**Avantages** :
- ✅ Gratuit
- ✅ Personnalisable
- ✅ Intégré à l'application

#### Option 2 : Django Health Check

Utiliser le package `django-health-check` :

```bash
pip install django-health-check
```

**Avantages** :
- ✅ Prêt à l'emploi
- ✅ Vérifications multiples (DB, cache, storage, etc.)

### 4.3 Monitoring des erreurs

#### Option 1 : Sentry (Recommandé)

**Avantages** :
- ✅ Détection automatique des erreurs Python
- ✅ Stack traces détaillées
- ✅ Alertes en temps réel
- ✅ Gratuit jusqu'à 5K événements/mois

**Configuration** :
```bash
pip install sentry-sdk
```

#### Option 2 : Rollbar

Alternative à Sentry avec fonctionnalités similaires.

### 4.4 Monitoring système

#### Option 1 : Prometheus + Grafana (Open Source)

**Avantages** :
- ✅ Gratuit et open source
- ✅ Très flexible
- ✅ Dashboards personnalisables
- ⚠️ Nécessite configuration

#### Option 2 : Datadog (Payant)

**Avantages** :
- ✅ Facile à configurer
- ✅ Monitoring complet (infra + app)
- ✅ APM (Application Performance Monitoring)
- ⚠️ Coûteux

#### Option 3 : New Relic (Payant)

Alternative à Datadog avec focus sur l'APM.

---

## 5. Configuration du monitoring

### 5.1 Health Check Endpoint (Django)

Créer un endpoint de health check dans votre application Django.

**Fichier** : `backend/source/gestion/views.py` (ou créer `health_views.py`)

```python
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.db import connection
from django.core.cache import cache
import time

class HealthCheckView(APIView):
    """
    Endpoint de health check pour le monitoring.
    Vérifie que l'application et la base de données sont opérationnelles.
    """
    permission_classes = []  # Pas d'authentification requise
    
    def get(self, request):
        health_status = {
            "status": "healthy",
            "timestamp": time.time(),
            "checks": {}
        }
        
        # Vérification de la base de données
        try:
            with connection.cursor() as cursor:
                cursor.execute("SELECT 1")
            health_status["checks"]["database"] = "ok"
        except Exception as e:
            health_status["status"] = "unhealthy"
            health_status["checks"]["database"] = f"error: {str(e)}"
        
        # Vérification du cache (optionnel)
        try:
            cache.set("health_check", "ok", 10)
            if cache.get("health_check") == "ok":
                health_status["checks"]["cache"] = "ok"
            else:
                health_status["checks"]["cache"] = "error"
        except Exception as e:
            health_status["checks"]["cache"] = f"error: {str(e)}"
        
        # Déterminer le code HTTP
        http_status = status.HTTP_200_OK if health_status["status"] == "healthy" else status.HTTP_503_SERVICE_UNAVAILABLE
        
        return Response(health_status, status=http_status)
```

**Ajouter dans** `backend/source/gestion/urls.py` :

```python
from .views import HealthCheckView

urlpatterns = [
    # ... autres URLs
    path("health/", HealthCheckView.as_view(), name="health_check"),
]
```

### 5.2 Configuration Sentry (Monitoring des erreurs)

**Installation** :
```bash
pip install sentry-sdk
```

**Configuration** : `backend/source/intia/settings.py`

```python
import sentry_sdk
from sentry_sdk.integrations.django import DjangoIntegration
from sentry_sdk.integrations.logging import LoggingIntegration

# Configuration Sentry (uniquement en production)
if not DEBUG:
    sentry_sdk.init(
        dsn="https://votre-dsn@sentry.io/votre-projet",
        integrations=[
            DjangoIntegration(),
            LoggingIntegration(level=logging.INFO, event_level=logging.ERROR),
        ],
        traces_sample_rate=0.1,  # 10% des transactions pour performance monitoring
        send_default_pii=False,  # Ne pas envoyer d'informations personnelles
        environment="production",
    )
```

### 5.3 Configuration des logs Django

**Configuration** : `backend/source/intia/settings.py`

```python
import logging
import os

LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'formatters': {
        'verbose': {
            'format': '{levelname} {asctime} {module} {message}',
            'style': '{',
        },
        'simple': {
            'format': '{levelname} {message}',
            'style': '{',
        },
    },
    'handlers': {
        'file': {
            'level': 'ERROR',
            'class': 'logging.FileHandler',
            'filename': os.path.join(BASE_DIR, 'logs', 'django_errors.log'),
            'formatter': 'verbose',
        },
        'console': {
            'level': 'INFO',
            'class': 'logging.StreamHandler',
            'formatter': 'simple',
        },
    },
    'root': {
        'handlers': ['console', 'file'],
        'level': 'INFO',
    },
    'loggers': {
        'django': {
            'handlers': ['console', 'file'],
            'level': 'INFO',
            'propagate': False,
        },
        'gestion': {
            'handlers': ['console', 'file'],
            'level': 'INFO',
            'propagate': False,
        },
    },
}

# Créer le dossier logs s'il n'existe pas
LOGS_DIR = os.path.join(BASE_DIR, 'logs')
os.makedirs(LOGS_DIR, exist_ok=True)
```

### 5.4 Script de monitoring personnalisé

Créer un script Python qui vérifie périodiquement la santé de l'application.

**Fichier** : `backend/scripts/monitor_health.py`

```python
#!/usr/bin/env python
"""
Script de monitoring pour vérifier la santé de l'application.
À exécuter via cron toutes les minutes.
"""
import requests
import sys
import json
from datetime import datetime

# Configuration
HEALTH_CHECK_URL = "https://votre-domaine.com/api/health/"
TIMEOUT = 10  # secondes
MAX_RESPONSE_TIME = 2  # secondes

def check_health():
    """Vérifie la santé de l'application."""
    try:
        start_time = datetime.now()
        response = requests.get(HEALTH_CHECK_URL, timeout=TIMEOUT)
        response_time = (datetime.now() - start_time).total_seconds()
        
        if response.status_code == 200:
            data = response.json()
            if data.get("status") == "healthy":
                print(f"✓ Health check OK - Response time: {response_time:.2f}s")
                return 0
            else:
                print(f"✗ Health check FAILED - Status: {data.get('status')}")
                return 1
        else:
            print(f"✗ Health check FAILED - HTTP {response.status_code}")
            return 1
            
    except requests.exceptions.Timeout:
        print(f"✗ Health check TIMEOUT (> {TIMEOUT}s)")
        return 1
    except requests.exceptions.ConnectionError:
        print(f"✗ Health check CONNECTION ERROR - Service unavailable")
        return 1
    except Exception as e:
        print(f"✗ Health check ERROR - {str(e)}")
        return 1

if __name__ == "__main__":
    exit_code = check_health()
    sys.exit(exit_code)
```

**Cron job** (Linux) :
```bash
# Vérifier toutes les minutes
* * * * * /usr/bin/python3 /chemin/vers/monitor_health.py >> /var/log/health_check.log 2>&1
```

---

## 6. Alertes et notifications

### 6.1 Niveaux d'alerte

| Niveau | Description | Action |
|--------|-------------|--------|
| **Critique** | Service complètement down | Alerte immédiate (SMS, Email, Slack) |
| **Important** | Performance dégradée (> 2s) | Alerte email dans les 5 minutes |
| **Avertissement** | Ressources élevées (> 80%) | Alerte email quotidienne |
| **Info** | Changements normaux | Log uniquement |

### 6.2 Canaux d'alerte

1. **Email** : Pour toutes les alertes
2. **SMS** : Pour les alertes critiques uniquement
3. **Slack/Teams** : Pour l'équipe technique
4. **PagerDuty/Opsgenie** : Pour les alertes critiques avec escalade

### 6.3 Configuration des alertes

#### UptimeRobot
- **Email** : Tous les incidents
- **SMS** : Seulement si down > 5 minutes
- **Webhook** : Pour intégration avec Slack

#### Sentry
- **Email** : Toutes les nouvelles erreurs
- **Slack** : Intégration directe
- **PagerDuty** : Pour erreurs critiques

---

## 7. Dashboard et rapports

### 7.1 Dashboard recommandé

Créer un dashboard qui affiche :

1. **Disponibilité** :
   - Uptime sur 24h, 7j, 30j
   - Incidents récents
   - Temps de réponse moyen

2. **Performance** :
   - Temps de réponse par endpoint
   - Requêtes par seconde
   - Taux d'erreur

3. **Ressources** :
   - CPU, RAM, Disk usage
   - Requêtes DB
   - Connexions actives

4. **Erreurs** :
   - Erreurs par type
   - Tendance sur 7 jours
   - Top erreurs

### 7.2 Outils de dashboard

- **Grafana** : Pour visualiser les métriques Prometheus
- **Datadog** : Dashboard intégré
- **UptimeRobot** : Dashboard simple pour uptime
- **Sentry** : Dashboard pour les erreurs

---

## 8. Plan d'action en cas d'incident

### 8.1 Procédure d'incident

1. **Détection** : Alerte reçue (email/SMS)
2. **Vérification** : Accéder au dashboard pour confirmer
3. **Diagnostic** :
   - Vérifier les logs
   - Vérifier les ressources système
   - Vérifier la base de données
4. **Action** :
   - Redémarrer le service si nécessaire
   - Contacter l'équipe si problème complexe
5. **Communication** : Informer les utilisateurs si impact important
6. **Post-mortem** : Analyser la cause après résolution

### 8.2 Checklist de diagnostic

- [ ] Le serveur répond-il ? (`ping`, `curl`)
- [ ] Le service Django tourne-t-il ? (`systemctl status gunicorn`)
- [ ] Nginx fonctionne-t-il ? (`systemctl status nginx`)
- [ ] La base de données est-elle accessible ? (`psql -U user -d db`)
- [ ] Y a-t-il des erreurs dans les logs ? (`tail -f logs/django_errors.log`)
- [ ] Les ressources sont-elles suffisantes ? (`htop`, `df -h`)
- [ ] Y a-t-il des problèmes réseau ? (`netstat`, `ss`)

### 8.3 Commandes utiles

```bash
# Vérifier les services
systemctl status gunicorn
systemctl status nginx
systemctl status postgresql

# Vérifier les logs
tail -f /var/log/nginx/error.log
tail -f /chemin/vers/logs/django_errors.log
journalctl -u gunicorn -f

# Vérifier les ressources
htop
df -h
free -h

# Vérifier les connexions
netstat -tulpn | grep :8000
ss -tulpn | grep :8000

# Redémarrer les services
systemctl restart gunicorn
systemctl restart nginx
```

---

## 9. Recommandations finales

### 9.1 Checklist de mise en place

- [ ] Configurer UptimeRobot (monitoring externe)
- [ ] Créer l'endpoint `/api/health/` dans Django
- [ ] Configurer Sentry pour les erreurs
- [ ] Configurer les logs Django
- [ ] Mettre en place les alertes email/SMS
- [ ] Créer un dashboard de monitoring
- [ ] Documenter la procédure d'incident
- [ ] Tester les alertes (simuler un incident)

### 9.2 Maintenance régulière

- **Quotidien** : Vérifier les alertes et les logs
- **Hebdomadaire** : Analyser les métriques de performance
- **Mensuel** : Réviser les seuils d'alerte et optimiser

### 9.3 Coûts estimés

| Outil | Plan gratuit | Plan payant |
|------|--------------|-------------|
| **UptimeRobot** | 50 monitors, 5 min | $7-49/mois |
| **Sentry** | 5K événements/mois | $26+/mois |
| **Datadog** | 14 jours essai | $15+/mois |
| **Prometheus+Grafana** | Gratuit | Gratuit (self-hosted) |

**Recommandation** : Commencer avec UptimeRobot (gratuit) + Sentry (gratuit) + Health Check Django (gratuit).

---

**Date de création** : 2024  
**Version** : 1.0  
**Auteur** : Équipe INTIA ASSURANCE

