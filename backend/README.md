## INTIA-ASSURANCE – Backend Django

### 1. Description

Backend de l'application de gestion des **clients** et **assurances** pour la société **INTIA-ASSURANCE** (Direction générale, INTIA-DOUALA, INTIA-YAOUNDÉ).  
API REST basée sur **Django** et **Django REST Framework**, consommée par un front-end **React.js**.

### 2. Technologies et outils utilisés

- **Langage** : Python (>= 3.10)
- **Framework backend** : Django
- **API REST** : Django REST Framework
- **Auth / Tokens** : djangorestframework-simplejwt (JWT)
- **Base de données** : PostgreSQL (recommandé) ou SQLite en développement
- **ORM** : ORM Django
- **CORS** : django-cors-headers
- **Gestion de configuration** : python-dotenv (fichier `.env`)
- **Outils de développement** :
  - Git (gestion de versions)
  - Postman / Insomnia (test de l'API)
  - pip / venv (environnement virtuel Python)





résumé clair du **rôle de chaque app** :

- **`core`**  
  - **Rôle**: Contient les éléments « de base » communs à tout le système.  
  - **Exemples**: modèle `Succursale` (INTIA-DOUALA, INTIA-YAOUNDÉ, Direction), constantes globales, utilitaires partagés entre les autres apps.

- **`users`**  
  - **Rôle**: Gérer les **utilisateurs** du système et leurs **rôles**.  
  - **Exemples**: modèle `User` (extension de `AbstractUser`), champs `role` (ADMIN, AGENT, DIRECTION), lien avec une `Succursale`, endpoints d’inscription/connexion, auth JWT, gestion des permissions.

- **`clients`**  
  - **Rôle**: Gérer les **clients** d’INTIA-ASSURANCE.  
  - **Exemples**: modèle `Client` (nom, prénom, type, contacts, succursale), API CRUD pour créer / modifier / supprimer / lister les clients, filtres par succursale, type de client, etc.

- **`assurances`**  
  - **Rôle**: Gérer les **contrats d’assurance** associés aux clients.  
  - **Exemples**: modèle `Assurance` (numéro, type, dates, montant, statut, lien vers `Client` et `Succursale`), API CRUD pour les contrats, filtres par statut, type, dates, succursale, client.

Si tu veux, je peux te proposer l’architecture des fichiers internes de chaque app (`models.py`, `serializers.py`, `views.py`, `urls.py`) pour que tout soit bien organisé.








# 3) Créer le projet Django (si pas encore fait, dans le dossier backend)
django-admin startproject intiassurance_backend .

# 4) Créer les applications
python manage.py startapp core
python manage.py startapp users
python manage.py startapp clients
python manage.py startapp assurances### 4. Configuration de la base de données

Dans `intiassurance_backend/settings.py`, adapter la section `DATABASES` :

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": "intiassurance_db",
        "USER": "postgres",
        "PASSWORD": "mot_de_passe",
        "HOST": "localhost",
        "PORT": "5432",
    }
}En développement, tu peux commencer avec SQLite :

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }
}### 5. Lancer le projet

# Appliquer les migrations
python manage.py migrate

# Créer un superuser
python manage.py createsuperuser

# Lancer le serveur de développement
python manage.py runserverL’API sera disponible sur `http://127.0.0.1:8000/`.