# Méthode de Test des Fonctionnalités - INTIA ASSURANCE

## 📋 Table des matières

1. [Vue d'ensemble](#vue-densemble)
2. [Types de tests](#types-de-tests)
3. [Structure des tests](#structure-des-tests)
4. [Stratégie de test par module](#stratégie-de-test-par-module)
5. [Exécution des tests](#exécution-des-tests)
6. [Couverture de code](#couverture-de-code)

---

## 1. Vue d'ensemble

Cette méthode de test couvre l'ensemble des fonctionnalités de l'application INTIA ASSURANCE selon une approche en pyramide de tests :

```
        /\
       /  \      Tests E2E (peu nombreux, critiques)
      /____\
     /      \    Tests d'intégration (API, vues)
    /________\
   /          \  Tests unitaires (nombreux, rapides)
  /____________\
```

### Principes

- **Tests unitaires** : Testent les composants isolés (modèles, sérialiseurs, permissions)
- **Tests d'intégration** : Testent les interactions entre composants (API, vues, base de données)
- **Tests fonctionnels** : Testent les scénarios utilisateur complets (E2E)
- **Tests de sécurité** : Vérifient les permissions et l'authentification

---

## 2. Types de tests

### 2.1 Tests unitaires

**Objectif** : Vérifier le comportement isolé des composants.

**Couverture** :
- ✅ Modèles (validation, méthodes, propriétés)
- ✅ Sérialiseurs (validation, transformation)
- ✅ Permissions personnalisées
- ✅ Utilitaires et helpers

**Exemples** :
- Création d'un client avec données valides/invalides
- Validation des champs obligatoires
- Méthodes `__str__` des modèles
- Filtrage par succursale dans les querysets

### 2.2 Tests d'intégration API (DRF)

**Objectif** : Vérifier le fonctionnement des endpoints REST.

**Couverture** :
- ✅ CRUD complet pour chaque ressource
- ✅ Authentification (JWT)
- ✅ Permissions par rôle
- ✅ Filtrage et pagination
- ✅ Codes HTTP appropriés

**Exemples** :
- `POST /api/clients/` avec authentification
- `GET /api/clients/` filtré par succursale pour un agent
- `PUT /api/assurances/{id}/` avec validation
- Accès refusé pour un utilisateur non autorisé

### 2.3 Tests d'intégration Web (Django Views)

**Objectif** : Vérifier les vues HTML et la navigation.

**Couverture** :
- ✅ Affichage des listes
- ✅ Création/Modification via formulaires
- ✅ Suppression avec confirmation
- ✅ Redirections après actions
- ✅ Authentification requise

**Exemples** :
- Accès à `/clients/` nécessite login
- Formulaire de création client fonctionne
- Suppression redirige vers la liste

### 2.4 Tests de sécurité et permissions

**Objectif** : Vérifier le contrôle d'accès et la sécurité.

**Couverture** :
- ✅ Un agent ne voit que sa succursale
- ✅ La direction voit toutes les succursales
- ✅ L'admin peut tout modifier
- ✅ Protection CSRF
- ✅ Validation des données sensibles

**Exemples** :
- Agent de DOUALA ne voit pas les clients de YAOUNDÉ
- Tentative d'accès non autorisé retourne 403
- Modification d'une succursale nécessite rôle ADMIN

### 2.5 Tests fonctionnels (Scénarios utilisateur)

**Objectif** : Vérifier les parcours utilisateur complets.

**Couverture** :
- ✅ Connexion → Création client → Création assurance
- ✅ Consultation → Modification → Suppression
- ✅ Filtrage et recherche
- ✅ Gestion des erreurs

**Exemples** :
- Scénario complet : Créer un client, lui ajouter une assurance, consulter, modifier, supprimer
- Scénario agent : Se connecter, voir uniquement ses clients, créer un nouveau client

---

## 3. Structure des tests

```
backend/source/gestion/
├── tests/
│   ├── __init__.py
│   ├── test_models.py          # Tests unitaires des modèles
│   ├── test_serializers.py     # Tests unitaires des sérialiseurs
│   ├── test_permissions.py     # Tests des permissions
│   ├── test_api.py             # Tests d'intégration API
│   ├── test_web_views.py       # Tests des vues web
│   ├── test_security.py        # Tests de sécurité
│   └── test_scenarios.py       # Tests fonctionnels (scénarios)
├── tests.py                    # Point d'entrée (peut importer depuis tests/)
└── factories.py                # Factories pour créer des données de test
```

### Factories (Fixtures réutilisables)

Utilisation de `factory_boy` pour créer des données de test facilement :

```python
# factories.py
import factory
from django.contrib.auth import get_user_model
from .models import Succursale, Client, Assurance

User = get_user_model()

class SuccursaleFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Succursale
    
    nom = factory.Sequence(lambda n: f"Succursale {n}")
    code = factory.Sequence(lambda n: f"SUC{n:03d}")

class UserFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = User
    
    username = factory.Sequence(lambda n: f"user{n}")
    email = factory.LazyAttribute(lambda obj: f"{obj.username}@example.com")
    role = "AGENT"
    succursale = factory.SubFactory(SuccursaleFactory)
```

---

## 4. Stratégie de test par module

### 4.1 Module Succursale

**Tests unitaires** :
- Création avec code unique
- Validation du code unique
- Méthode `__str__`

**Tests API** :
- `GET /api/succursales/` (lecture pour tous)
- `POST /api/succursales/` (création admin uniquement)
- `PUT /api/succursales/{id}/` (modification admin uniquement)
- `DELETE /api/succursales/{id}/` (suppression admin uniquement)

**Tests de sécurité** :
- Agent ne peut pas créer/modifier
- Direction peut lire mais pas modifier

### 4.2 Module Client

**Tests unitaires** :
- Création avec données valides
- Validation des champs obligatoires
- Filtrage par succursale
- Méthode `__str__`

**Tests API** :
- CRUD complet
- Filtrage par succursale pour agent
- Accès global pour direction/admin

**Tests Web** :
- Liste des clients
- Formulaire de création
- Formulaire de modification
- Suppression avec confirmation

**Tests de sécurité** :
- Agent voit uniquement sa succursale
- Direction voit toutes les succursales

### 4.3 Module Assurance

**Tests unitaires** :
- Création avec numéro unique
- Validation des dates (début < fin)
- Calcul automatique du statut (expiré si date_fin < aujourd'hui)
- Relation avec client et succursale

**Tests API** :
- CRUD complet
- Filtrage par client, type, statut, succursale
- Validation des dates

**Tests Web** :
- Liste des assurances
- Formulaire de création
- Formulaire de modification
- Suppression

**Tests de sécurité** :
- Agent voit uniquement les assurances de sa succursale
- Direction voit toutes les assurances

### 4.4 Module Authentification

**Tests API** :
- `POST /api/auth/login/` retourne un token
- `GET /api/auth/me/` retourne les infos utilisateur
- Token invalide retourne 401
- Refresh token fonctionne

**Tests Web** :
- Page de login accessible sans authentification
- Redirection après login
- Logout fonctionne
- Accès protégé redirige vers login

---

## 5. Exécution des tests

### Commandes de base

```bash
# Tous les tests
python manage.py test

# Tests d'une app spécifique
python manage.py test gestion

# Tests d'un fichier spécifique
python manage.py test gestion.tests.test_models

# Tests d'une classe spécifique
python manage.py test gestion.tests.test_models.ClientModelTest

# Tests d'une méthode spécifique
python manage.py test gestion.tests.test_models.ClientModelTest.test_client_creation

# Mode verbeux (détails)
python manage.py test --verbosity=2

# Garder la base de test (pour inspection)
python manage.py test --keepdb
```

### Avec couverture de code

```bash
# Installation
pip install coverage

# Exécution avec couverture
coverage run --source='.' manage.py test gestion
coverage report
coverage html  # Génère un rapport HTML dans htmlcov/
```

### Tests en parallèle (Django 3.1+)

```bash
python manage.py test --parallel
```

---

## 6. Couverture de code

### Objectifs de couverture

- **Modèles** : 100% (critique pour la logique métier)
- **Sérialiseurs** : 90%+
- **Vues API** : 85%+
- **Vues Web** : 80%+
- **Permissions** : 100% (critique pour la sécurité)
- **Global** : 80%+ minimum

### Rapport de couverture

```bash
# Générer le rapport
coverage run --source='gestion' manage.py test gestion
coverage report -m
coverage html

# Ouvrir le rapport HTML
# Windows
start htmlcov/index.html
# Linux/Mac
open htmlcov/index.html
```

---

## 7. Bonnes pratiques

### ✅ À faire

- **Nommer clairement** : `test_client_creation_with_valid_data`
- **Un test = une assertion** (quand possible)
- **Utiliser des factories** pour les données de test
- **Isoler les tests** : chaque test doit être indépendant
- **Tester les cas limites** : valeurs nulles, chaînes vides, dates invalides
- **Tester les erreurs** : 400, 401, 403, 404, 500
- **Documenter les tests complexes** avec des commentaires

### ❌ À éviter

- Tests qui dépendent d'autres tests
- Données de test hardcodées partout
- Tests trop longs (scénarios complexes)
- Ignorer les cas d'erreur
- Tests qui ne testent rien (assertions vides)

---

## 8. Exemples de tests

Voir les fichiers dans `tests/` pour des exemples concrets :
- `test_models.py` : Exemples de tests unitaires
- `test_api.py` : Exemples de tests API
- `test_web_views.py` : Exemples de tests web
- `test_security.py` : Exemples de tests de sécurité

---

## 9. Intégration continue (CI)

### GitHub Actions (exemple)

```yaml
# .github/workflows/tests.yml
name: Tests

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Set up Python
        uses: actions/setup-python@v2
        with:
          python-version: '3.11'
      - name: Install dependencies
        run: |
          pip install -r requirements.txt
          pip install coverage
      - name: Run tests
        run: |
          coverage run --source='gestion' manage.py test gestion
          coverage report
```

---

## 10. Checklist de test

Avant de considérer une fonctionnalité comme testée :

- [ ] Tests unitaires pour les modèles
- [ ] Tests unitaires pour les sérialiseurs
- [ ] Tests API pour tous les endpoints
- [ ] Tests de permissions (rôles)
- [ ] Tests de sécurité (accès non autorisé)
- [ ] Tests web pour les vues principales
- [ ] Tests des cas limites et erreurs
- [ ] Couverture de code > 80%
- [ ] Tous les tests passent
- [ ] Documentation des tests complexes

---

**Date de création** : 2024  
**Version** : 1.0  
**Auteur** : Équipe INTIA ASSURANCE

