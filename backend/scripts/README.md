# Scripts de Monitoring

Ce dossier contient les scripts utilitaires pour le monitoring de l'application INTIA ASSURANCE.

## Scripts disponibles

### `monitor_health.py`

Script de monitoring pour vérifier la santé de l'application.

**Usage** :
```bash
python monitor_health.py [--url URL] [--timeout TIMEOUT] [--verbose] [--json]
```

**Exemples** :
```bash
# Monitoring local
python monitor_health.py --url http://127.0.0.1:8000 --verbose

# Monitoring production
python monitor_health.py --url https://intia-assurance.com --json

# Avec timeout personnalisé
python monitor_health.py --url https://intia-assurance.com --timeout 5
```

**Options** :
- `--url` : URL de base de l'application (défaut: http://127.0.0.1:8000)
- `--timeout` : Timeout en secondes (défaut: 10)
- `--verbose` : Affichage détaillé
- `--json` : Sortie au format JSON

**Code de sortie** :
- `0` : Application saine
- `1` : Application en problème

## Intégration avec Cron

Pour exécuter automatiquement le script toutes les minutes :

```bash
# Éditer le crontab
crontab -e

# Ajouter cette ligne (ajuster les chemins)
* * * * * /usr/bin/python3 /chemin/vers/scripts/monitor_health.py --url https://votre-domaine.com >> /var/log/health_check.log 2>&1
```

## Intégration avec des outils de monitoring

Le script peut être utilisé avec :
- **UptimeRobot** : Via HTTP monitor pointant vers `/api/health/`
- **Nagios** : Via plugin NRPE
- **Zabbix** : Via UserParameter
- **Prometheus** : Via exporter personnalisé

## Logs

Les logs peuvent être redirigés vers un fichier :
```bash
python monitor_health.py --url https://votre-domaine.com >> /var/log/health_check.log 2>&1
```

Pour analyser les logs :
```bash
# Voir les dernières lignes
tail -f /var/log/health_check.log

# Compter les erreurs
grep -c "unhealthy" /var/log/health_check.log
```

