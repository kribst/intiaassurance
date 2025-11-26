
### Prérequis

- **Python 3.8+** (testé avec Python 3.13)
- **pip** (gestionnaire de paquets Python)
- **Node.js 16+** (pour le frontend React, optionnel)
- **npm** ou **yarn** (pour le frontend React, optionnel)

### Installation Backend

1. **Cloner ou accéder au projet**
   cd "C:\Users\ilass\mes programmes\INTIADOUALA\backend\source"
   2. **Créer un environnement virtuel** 
   
   python -m venv env
   3. **Activer l'environnement virtuel**

   **Windows PowerShell :**wershell
   .\env\Scripts\Activate.ps1
      **Windows CMD :**
 
   env\Scripts\activate.bat
      **Linux/Mac :**
  
   source env/bin/activate
   4. **Installer les dépendances**
  
   pip install -r ../requirements.txt
      Si `requirements.txt` n'existe pas, créez-le avec :
   Django==5.0.4
   djangorestframework==3.15.1
   djangorestframework-simplejwt==5.3.1
   django-cors-headers==4.3.1
   python-dotenv==1.0.1
   5. **Configurer la base de données**
   python manage.py makemigrations
   python manage.py migrate
   6. **Créer un superutilisateur**
   python manage.py createsuperuser
   7. **Lancer le serveur de développement**
   python manage.py runserver
   8. **Accéder à l'application**
   - Application web : http://127.0.0.1:8000/
   - Interface admin : http://127.0.0.1:8000/admin/
   - Page de connexion : http://127.0.0.1:8000/accounts/login/

### Installation Frontend (optionnel - en développement)

1. **Accéder au dossier frontend**
   cd "../../frontend/intia"
   2. **Installer les dépendances**
   npm install
   3. **Lancer le serveur de développement**
   
   npm start
   4. **Accéder à l'application React**
   - http://localhost:3000/

**Note :** Le frontend React est en cours de développement et peut ne pas être entièrement fonctionnel. L'application Django (backend + templates HTML) est opérationnelle.

---

## ⚙️ Configuration

### Variables d'environnement (optionnel)

Créez un fichier `.env` dans `backend/source/` :

SECRET_KEY=votre-cle-secrete-ici
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1### Configuration de la base de données

Par défaut, le projet utilise **SQLite** (fichier `db.sqlite3`).

Le CORS est configuré pour accepter toutes les origines en développement (`CORS_ALLOW_ALL_ORIGINS = True`).

En production, configurez les origines autorisées :
ython
CORS_ALLOWED_ORIGINS = [
    "https://votre-domaine.com",
    "https://www.votre-domaine.com",
]---

## 📖 Utilisation

### Interface Web (Django Templates)

L'application Django fournit une interface web complète :

#### Routes principales

- **Accueil** : http://127.0.0.1:8000/
- **Connexion** : http://127.0.0.1:8000/accounts/login/
- **Liste des clients** : http://127.0.0.1:8000/clients/
- **Créer un client** : http://127.0.0.1:8000/clients/nouveau/
- **Liste des assurances** : http://127.0.0.1:8000/assurances/
- **Créer une assurance** : http://127.0.0.1:8000/assurances/nouveau/

#### Fonctionnalités

1. **Authentification**
   - Connexion avec username/password
   - Déconnexion
   - Gestion des rôles (Admin, Agent, Direction)

2. **Gestion des clients**
   - Liste des clients (filtrage par succursale pour les agents)
   - Création d'un client
   - Modification d'un client
   - Suppression d'un client

3. **Gestion des contrats d'assurance**
   - Liste des contrats
   - Création d'un contrat
   - Modification d'un contrat
   - Suppre