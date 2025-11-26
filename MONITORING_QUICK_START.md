# Guide Rapide - Mise en place du Monitoring

## 🚀 Démarrage rapide

### 1. Installer les dépendances

```bash
cd backend/source
pip install -r ../requirements.txt
```

### 2. Tester les endpoints de health check

```bash
# Démarrer le serveur Django
python manage.py runserver

# Dans un autre terminal, tester les endpoints
curl http://127.0.0.1:8000/api/health/
curl http://127.0.0.1:8000/api/health/db/
curl http://127.0.0.1:8000/api/health/full/
```

### 3. Utiliser le script de monitoring

```bash
# Tester le script de monitoring
python ../scripts/monitor_health.py --url http://127.0.0.1:8000 --verbose

# Mode JSON (pour intégration)
python ../scripts/monitor_health.py --url http://127.0.0.1:8000 --json
```

### 4. Configurer UptimeRobot (Monitoring externe)

1. **Créer un compte** : https://uptimerobot.com
2. **Ajouter un monitor** :
   - Type : HTTP(s)
   - URL : `https://votre-domaine.com/api/health/`
   - Intervalle : 5 minutes
   - Alertes : Email
3. **Tester** : Vérifier que les alertes fonctionnent

### 5. Configurer Sentry (Monitoring des erreurs)

1. **Créer un compte** : https://sentry.io
2. **Créer un projet Django**
3. **Installer** :
   ```bash
   pip install sentry-sdk
   ```
4. **Configurer** : Voir `METHODE_MONITORING.md` section 5.2

## 📊 Endpoints disponibles

| Endpoint | Description | Authentification |
|----------|-------------|-------------------|
| `/api/health/` | Vérification basique | Non requise |
| `/api/health/db/` | Vérification DB | Non requise |
| `/api/health/cache/` | Vérification cache | Non requise |
| `/api/health/full/` | Vérification complète | Non requise |

## 🔧 Configuration Cron (Linux)

Pour exécuter le script de monitoring toutes les minutes :

```bash
# Éditer le crontab
crontab -e

# Ajouter cette ligne
* * * * * /usr/bin/python3 /chemin/vers/scripts/monitor_health.py --url https://votre-domaine.com >> /var/log/health_check.log 2>&1
```

## 📧 Alertes recommandées

### Niveau 1 : Email (tous les incidents)
- Configuration dans UptimeRobot
- Configuration dans Sentry

### Niveau 2 : SMS (incidents critiques uniquement)
- UptimeRobot : Seulement si down > 5 minutes
- Coût : ~$0.01 par SMS

### Niveau 3 : Slack/Teams (équipe technique)
- Webhook UptimeRobot → Slack
- Intégration Sentry → Slack

## ✅ Checklist de mise en place

- [ ] Endpoints de health check fonctionnent
- [ ] Script de monitoring testé
- [ ] UptimeRobot configuré
- [ ] Sentry configuré (optionnel mais recommandé)
- [ ] Alertes email configurées
- [ ] Cron job configuré (si applicable)
- [ ] Documentation partagée avec l'équipe

## 🆘 En cas de problème

1. **Vérifier les logs** :
   ```bash
   tail -f logs/django_errors.log
   ```

2. **Vérifier les services** :
   ```bash
   systemctl status gunicorn
   systemctl status nginx
   ```

3. **Tester manuellement** :
   ```bash
   python scripts/monitor_health.py --url https://votre-domaine.com --verbose
   ```

4. **Consulter** : `METHODE_MONITORING.md` section 8 (Plan d'action)

## 📚 Documentation complète

Pour plus de détails, consultez `METHODE_MONITORING.md`.

