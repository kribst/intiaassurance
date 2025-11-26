# Guide Rapide - Exécution des Tests

## Installation des dépendances

```bash
# Activer l'environnement virtuel
cd backend/source
.\env\Scripts\Activate.ps1  # Windows PowerShell
# ou
source env/bin/activate  # Linux/Mac

# Installer factory_boy pour les factories de test
pip install factory-boy
```

## Exécution des tests

### Tous les tests
```bash
python manage.py test gestion
```

### Tests spécifiques
```bash
# Tests des modèles uniquement
python manage.py test gestion.tests.test_models

# Tests API uniquement
python manage.py test gestion.tests.test_api

# Tests de sécurité uniquement
python manage.py test gestion.tests.test_security

# Tests web uniquement
python manage.py test gestion.tests.test_web_views
```

### Mode verbeux (voir les détails)
```bash
python manage.py test gestion --verbosity=2
```

## Couverture de code

```bash
# Installer coverage
pip install coverage

# Exécuter les tests avec couverture
coverage run --source='gestion' manage.py test gestion

# Voir le rapport
coverage report

# Générer un rapport HTML
coverage html
# Ouvrir htmlcov/index.html dans votre navigateur
```

## Structure des tests

```
gestion/
├── tests/
│   ├── test_models.py       # Tests unitaires des modèles
│   ├── test_serializers.py  # Tests des sérialiseurs
│   ├── test_api.py          # Tests d'intégration API
│   ├── test_security.py     # Tests de sécurité/permissions
│   └── test_web_views.py    # Tests des vues web
├── factories.py             # Factories pour créer des données de test
└── tests.py                 # Point d'entrée (importe tous les tests)
```

## Exemples de tests

### Test unitaire (modèle)
```python
def test_client_creation(self):
    client = ClientFactory(nom="Dupont", prenom="Jean")
    self.assertEqual(client.nom, "Dupont")
```

### Test API
```python
def test_list_clients(self):
    self.authenticate_user(self.agent)
    url = reverse("client-list")
    response = self.client.get(url)
    self.assertEqual(response.status_code, 200)
```

### Test de sécurité
```python
def test_agent_cannot_access_other_succursale(self):
    self.authenticate_user(self.agent_douala)
    url = reverse("client-detail", args=[client_yaounde.id])
    response = self.client.get(url)
    self.assertEqual(response.status_code, 404)  # Non autorisé
```

## Résolution de problèmes

### Erreur : "ModuleNotFoundError: No module named 'factory_boy'"
```bash
pip install factory-boy
```

### Erreur : "Reverse not found"
Vérifiez que les URLs sont bien configurées dans `gestion/urls.py` et `gestion/web_urls.py`.

### Tests qui échouent
- Vérifiez que la base de données de test est à jour : `python manage.py migrate`
- Vérifiez les imports dans les fichiers de test
- Utilisez `--verbosity=2` pour plus de détails

## Prochaines étapes

1. Lire `METHODE_TEST.md` pour la méthodologie complète
2. Ajouter vos propres tests dans les fichiers appropriés
3. Maintenir une couverture de code > 80%
4. Exécuter les tests avant chaque commit

