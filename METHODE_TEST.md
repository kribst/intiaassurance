# Méthode de Test des Fonctionnalités - INTIA ASSURANCE

## 📋 Table des matières

1. [Vue d'ensemble](#vue-densemble)
2. [Types de tests](#types-de-tests)
3. [Structure des tests](#structure-des-tests)
4. [Stratégie de test par module](#stratégie-de-test-par-module)
5. [Exécution des tests](#exécution-des-tests)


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
- **Tests fonctionnels** : Testent les scénarios utilisateur complets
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
- ✅ Codes HTTP appropriés et lisible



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

 L'admin peut tout modifier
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
