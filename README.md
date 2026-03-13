# Gestion des Tâches ESMT - Application Collaborative

**Version 1.0.0** | Django 5.1 | Angular 17 | Python 3.10+ | DRF 3.16

## Table des matières

- [Introduction](#introduction)
- [Présentation générale](#présentation-générale)
- [Objectifs et fonctionnalités](#objectifs-et-fonctionnalités)
- [Architecture technique](#architecture-technique)
- [Technologies utilisées](#technologies-utilisées)
- [Installation et configuration](#installation-et-configuration)
- [Structure du projet](#structure-du-projet)
- [Modèles de données](#modèles-de-données)
- [Documentation API](#documentation-api)
- [Composants Angular](#composants-angular)
- [Système de permissions](#système-de-permissions)
- [Calcul des primes](#calcul-des-primes)
- [Tests et validation](#tests-et-validation)
- [Recommandations pour la production](#recommandations-pour-la-production)
- [Conclusion](#conclusion)

## Introduction

Gestion des Tâches ESMT est une plateforme collaborative innovante conçue pour faciliter la gestion intégrée des projets et tâches académiques. Cette application moderne offre une expérience utilisateur fluide et intuitive, permettant une collaboration efficace entre enseignants et étudiants.

### Vue d'ensemble

L'application repose sur une architecture moderne qui sépare clairement les responsabilités entre le backend et le frontend, garantissant une performance optimale et une maintenabilité facilitée. Cette approche permet une scalabilité et une flexibilité maximales pour l'évolution future de la plateforme.

### Avantages clés

**Pour l'utilisateur final:**
- Interface moderne et responsive accessible depuis n'importe quel navigateur
- Expérience utilisateur fluide sans rechargement de page
- Collaboration en temps réel avec d'autres utilisateurs
- Notifications instantanées des mises à jour importantes
- Accès depuis tous les appareils (PC, tablette, smartphone)

**Pour l'institution (ESMT):**
- Solution centralisée pour toutes les activités académiques
- Suivi en temps réel des performances des étudiants
- Automatisation du calcul des primes et des évaluations
- Sécurité des données avec contrôle d'accès granulaire
- Prête pour l'adoption et le déploiement immédiat

## Présentation générale

Gestion des Tâches ESMT est une plateforme web développée pour l'École Supérieure Multinationale des Télécommunications (ESMT). Cette application offre une solution complète de gestion collaborative des projets et tâches académiques, facilitant la coordination entre enseignants et étudiants.

### Contexte et objectif

L'application centralise les activités académiques en permettant:
- La création, la gestion et le suivi de projets collaboratifs
- L'assignation et la progression des tâches avec notifications
- L'analyse des performances individuelles
- Le calcul automatisé des primes en fonction des résultats
- La collaboration en temps réel via chat
- La gestion d'un calendrier intégré pour les deadlines

### Profils d'utilisateurs

**Étudiants**
- Accédent aux projets auxquels ils sont assignés
- Exécutent les tâches et mettent à jour leur statut
- Consultent leurs statistiques de performance
- Participent au chat du projet

**Professeurs**
- Créent et administrent les projets
- Définissent les tâches et assignent les ressources
- Suivent les performances des étudiants
- Accèdent au tableau de bord d'évaluation
- Calcul automatisé des primes (30 000 FCFA pour 90%, 100 000 FCFA pour 100%)

## Objectifs et fonctionnalités

### 1. Gestion des utilisateurs

**Authentification et inscription**
- Système d'inscription sécurisé avec validation d'email
- Connexion avec tokens JWT
- Gestion des deux profils: Étudiant et Professeur
- Récupération de mot de passe

**Gestion des profils**
- Modification des informations personnelles
- Téléchargement et gestion des avatars
- Affichage des statistiques personnelles
- Historique des activités

### 2. Gestion des projets

**Création et administration**
- Création de projets avec titre et description
- Modification et suppression par le créateur
- Attribution de membres aux projets
- Gestion des permissions par projet

**Collaboration**
- Addition et suppression de membres
- Suivi du calendrier du projet
- Historique des modifications

### 3. Gestion des tâches

**Création et suivi**
- Création de tâches avec titre et description
- Statuts: À faire, En cours, Terminé
- Assignation aux utilisateurs
- Fixation des dates limites
- Priorisation des tâches

**Restrictions**
- Seuls les créateurs de projets peuvent gérer les tâches
- Les utilisateurs assignés mettent à jour le statut
- Audit complet des modifications
- Enregistrement de la date de fin réelle pour calcul des primes

### 4. Système de statistiques et primes

**Calcul des performances**
- Suivi du taux de réalisation des tâches
- Mesure du respect des délais
- Génération de rapports de performance
- Calcul trimestriel et annuel

**Système de primes**
- Prime de 30 000 FCFA pour 90% de tâches dans les délais
- Prime de 100 000 FCFA pour 100% de tâches dans les délais
- Historique complet des primes octroyées

### 5. Collaboration et communication

**Chat en temps réel**
- Communication instantanée entre membres du projet
- Historique des messages persistant
- Intégration avec WebSocket via Django Channels
- Messages non lus

**Calendrier intégré**
- Visualisation des deadlines de tâches
- Synchronisation avec les projets
- Notifications des tâches proches du délai

**Notifications**
- Rappels de deadline
- Assignation de tâches
- Invitation au projet
- Achèvement de tâches

## Architecture technique

### Architecture générale

L'application suit une architecture client-serveur moderne avec séparation claire des responsabilités:

```
Frontend (Angular 17)
    HTTP/REST + WebSocket
         |
    Backend (Django 5.1 + DRF)
         |
    Base de données (SQLite)
```

### Flow d'authentification

1. Utilisateur envoie credentials (username, password)
2. Backend génère JWT access token et refresh token
3. Frontend stocke les tokens localement
4. Chaque requête inclut l'access token dans le header Authorization
5. Si token expiré, utilisation du refresh token
6. Logout efface les tokens

### Communication temps réel

- WebSocket établit une connexion persistante
- Django Channels gère les connexions pour le chat
- Messages envoyés et reçus en temps réel
- Intégration avec Redis pour les sessions

## Technologies utilisées

### Backend

| Composant | Technologie | Version | Utilisation |
|-----------|-------------|---------|------------|
| Framework | Django | 5.1.6 | Framework web principal |
| API REST | Django REST Framework | 3.16.1 | Création d'endpoints API |
| Authentification | djangorestframework-simplejwt | 5.5.1 | Tokens JWT |
| WebSocket | Django Channels | 4.2.1 | Chat en temps réel |
| Cache | redis | 5.0.1 | Cache et broker Celery |
| Tâches asynchrones | Celery | 5.4.0 | Tâches programmées |
| CORS | django-cors-headers | 4.9.0 | Requêtes cross-origin |
| Filtrage | django-filter | 25.1 | Filtrage des requêtes |
| Images | Pillow | 12.1.1 | Traitement des avatars |
| Tests | pytest-django | 4.12.0 | Framework de test |
| ORM | Django ORM | N/A | Abstraction BD |

### Frontend

| Composant | Technologie | Version | Utilisation |
|-----------|-------------|---------|------------|
| Framework | Angular | 17 | Framework web principal |
| Langage | TypeScript | 5+ | Typage fort |
| HTTP Client | HttpClientModule | 17 | Appels API |
| Routing | Angular Router | 17 | Routage SPA |
| Gestion d'état | NgRx | 17 | State management |
| Build | Angular CLI | 17 | Compilation |

### Base de données

- **SQLite 3** pour le développement
- **Django ORM** pour l'abstraction de la BD
- **Migrations** gérées automatiquement

### Infrastructure

- **Runtime**: Python 3.10+
- **Serveur ASGI**: Daphne 4.1.0
- **Gestion des dépendances**: pip
- **Tests**: pytest, pytest-django

## Installation et configuration

### Prérequis

1. **Python 3.10 ou supérieur**
   ```bash
   python --version
   ```

2. **Node.js et npm** (pour Angular)
   ```bash
   node --version
   npm --version
   ```

3. **Git**

### Configuration du Backend

#### Étape 1: Installation des dépendances

```bash
cd backend
pip install -r requirements.txt
```

#### Étape 2: Configuration des variables d'environnement

Créez un fichier `.env` dans le dossier `backend`:

```plaintext
SECRET_KEY=your-secret-key-change-this
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
CORS_ALLOWED_ORIGINS=http://localhost:4200

DATABASE_ENGINE=django.db.backends.sqlite3
DATABASE_NAME=db.sqlite3

JWT_SECRET_KEY=your-jwt-secret-key
JWT_ALGORITHM=HS256
JWT_ACCESS_TOKEN_LIFETIME=3600
JWT_REFRESH_TOKEN_LIFETIME=604800

REDIS_URL=redis://localhost:6379/0

EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend
```

#### Étape 3: Migrations de la base de données

```bash
python manage.py migrate
```

#### Étape 4: Création d'un superutilisateur

```bash
python manage.py createsuperuser
```

#### Étape 5: Lancement du serveur

```bash
python manage.py runserver
```

L'API est accessible sur `http://localhost:8000/api`.

L'administration Django est sur `http://localhost:8000/admin`.

### Configuration du Frontend

#### Étape 1: Installation des dépendances

```bash
cd frontend
npm install
```

#### Étape 2: Configuration de l'environnement

Éditez `src/environments/environment.ts`:

```typescript
export const environment = {
  production: false,
  apiUrl: 'http://localhost:8000/api',
  wsUrl: 'ws://localhost:8000/ws'
};
```

#### Étape 3: Lancement du serveur de développement

```bash
ng serve
```

L'application est accessible sur `http://localhost:4200`.

#### Étape 4: Build pour la production

```bash
ng build --prod
```

Les fichiers compilés sont dans `dist/`.

## Structure du projet

### Backend

```
backend/
├── config/
│   ├── settings.py          # Configuration Django
│   ├── urls.py              # Routage principal
│   ├── asgi.py              # Configuration ASGI (WebSocket)
│   └── wsgi.py              # Configuration WSGI
│
├── users/
│   ├── models.py            # Modèle User (role: student/professor)
│   ├── serializers.py       # Sérialisation des utilisateurs
│   ├── views.py             # Endpoints d'authentification et profil
│   ├── admin.py             # Configuration admin Django
│   └── migrations/          # Migrations BD
│
├── projects/
│   ├── models.py            # Modèle Project
│   ├── serializers.py       # Sérialisation des projets
│   ├── views.py             # Endpoints de gestion des projets
│   ├── permissions.py       # Permissions personnalisées
│   └── migrations/
│
├── tasks/
│   ├── models.py            # Modèle Task
│   ├── serializers.py       # Sérialisation des tâches
│   ├── views.py             # Endpoints de gestion des tâches
│   ├── filters.py           # Filtres de recherche
│   └── migrations/
│
├── chat/
│   ├── models.py            # Modèles ChatRoom et Message
│   ├── consumers.py         # Consommateurs WebSocket (Channels)
│   ├── routing.py           # Routage WebSocket
│   ├── serializers.py       # Sérialisation des messages
│   ├── views.py             # Endpoints chat
│   └── migrations/
│
├── calendar_app/
│   ├── models.py            # Modèle CalendarEvent
│   ├── serializers.py       # Sérialisation des événements
│   ├── views.py             # Endpoints calendrier
│   └── migrations/
│
├── notifications/
│   ├── models.py            # Modèle Notification
│   ├── serializers.py       # Sérialisation des notifications
│   ├── views.py             # Endpoints notifications
│   └── migrations/
│
├── manage.py                # Gestion Django
├── requirements.txt         # Dépendances Python
├── pytest.ini              # Configuration pytest
├── conftest.py             # Configuration des tests
└── media/                  # Fichiers media
```

### Frontend

```
frontend/
├── src/
│   ├── app/
│   │   ├── modules/
│   │   │   ├── auth/           # Module d'authentification
│   │   │   ├── dashboard/      # Tableau de bord
│   │   │   ├── projects/       # Gestion des projets
│   │   │   ├── tasks/          # Gestion des tâches
│   │   │   ├── chat/           # Chat en temps réel
│   │   │   └── calendar/       # Calendrier
│   │   │
│   │   ├── services/           # Services API
│   │   ├── guards/            # Guards d'authentification
│   │   ├── interceptors/      # Intercepteurs HTTP
│   │   ├── models/            # Interfaces TypeScript
│   │   └── app.component.ts   # Composant racine
│   │
│   ├── assets/                # Ressources statiques
│   ├── environments/          # Configuration d'environnement
│   ├── styles.css            # Styles globaux
│   ├── main.ts              # Point d'entrée
│   └── index.html           # HTML principal
│
├── angular.json             # Configuration Angular
├── tsconfig.json           # Configuration TypeScript
├── package.json            # Dépendances npm
└── proxy.conf.json         # Configuration proxy développement
```

## Modèles de données

### Modèle User

```python
class User(AbstractUser):
    ROLE_CHOICES = (
        ('student', 'Etudiant'),
        ('professor', 'Professeur'),
    )
    
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='student')
    avatar = models.ImageField(upload_to='avatars/', null=True, blank=True)
    bio = models.TextField(blank=True, default='')
    phone = models.CharField(max_length=20, blank=True, default='')
```

**Attributs principaux**
- `username`: Identifiant unique
- `email`: Adresse email unique
- `role`: student ou professor
- `avatar`: Image de profil
- `bio`: Biographie utilisateur

### Modèle Project

```python
class Project(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField()
    creator = models.ForeignKey(User, on_delete=models.CASCADE, 
                               related_name='created_projects')
    members = models.ManyToManyField(User, related_name='projects')
    created_at = models.DateTimeField(auto_now_add=True)
```

**Attributs principaux**
- `name`: Titre du projet
- `description`: Description détaillée
- `creator`: Créateur du projet (professeur)
- `members`: Membres du projet
- `created_at`: Date de création

### Modèle Task

```python
class Task(models.Model):
    STATUS_CHOICES = (
        ('todo', 'À faire'),
        ('in_progress', 'En cours'),
        ('done', 'Terminé'),
    )
    
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True, default='')
    deadline = models.DateTimeField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='todo')
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='tasks')
    assigned_to = models.ForeignKey(User, on_delete=models.CASCADE, related_name='assigned_tasks')
    created_at = models.DateTimeField(auto_now_add=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    date_fin_reelle = models.DateTimeField(null=True, blank=True)
```

**Attributs principaux**
- `title`: Titre de la tâche
- `description`: Description détaillée
- `deadline`: Date limite
- `status`: À faire, En cours, Terminé
- `assigned_to`: Utilisateur assigné
- `date_fin_reelle`: Date de fin réelle (pour primes)

**Méthodes importantes**

```python
def is_completed_on_time(self):
    """Vérifie si complétée dans les délais"""
    if self.status == 'done' and self.date_fin_reelle:
        return self.date_fin_reelle <= self.deadline
    return None

def is_late(self):
    """Vérifie si en retard"""
    if self.status != 'done' and self.deadline < timezone.now():
        return True
    return False
```

### Modèle ChatRoom

```python
class ChatRoom(models.Model):
    name = models.CharField(max_length=255)
    project = models.OneToOneField(Project, on_delete=models.CASCADE, 
                                   related_name='chat_room')
    participants = models.ManyToManyField(User, related_name='chat_rooms')
    created_at = models.DateTimeField(auto_now_add=True)
```

### Modèle Message

```python
class Message(models.Model):
    room = models.ForeignKey(ChatRoom, on_delete=models.CASCADE, related_name='messages')
    sender = models.ForeignKey(User, on_delete=models.CASCADE, related_name='sent_messages')
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)
```

### Modèle CalendarEvent

```python
class CalendarEvent(models.Model):
    EVENT_TYPE_CHOICES = (
        ('task_deadline', 'Deadline de tache'),
        ('project_milestone', 'Jalon de projet'),
        ('meeting', 'Reunion'),
        ('reminder', 'Rappel'),
    )
    
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True, default='')
    event_type = models.CharField(max_length=50, choices=EVENT_TYPE_CHOICES)
    start_datetime = models.DateTimeField()
    end_datetime = models.DateTimeField(null=True, blank=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='calendar_events')
    task = models.ForeignKey(Task, on_delete=models.CASCADE, null=True, blank=True)
    project = models.ForeignKey(Project, on_delete=models.CASCADE, null=True, blank=True)
    color = models.CharField(max_length=7, default='#3788d8')
    created_at = models.DateTimeField(auto_now_add=True)
```

### Modèle Notification

```python
class Notification(models.Model):
    TYPE_CHOICES = (
        ('deadline_reminder', 'Rappel de deadline'),
        ('task_assigned', 'Tache assignee'),
        ('task_completed', 'Tache terminee'),
        ('project_invite', 'Invitation au projet'),
    )
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='notifications')
    task = models.ForeignKey(Task, on_delete=models.CASCADE, null=True, blank=True)
    notification_type = models.CharField(max_length=50, choices=TYPE_CHOICES)
    title = models.CharField(max_length=255)
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
```

## Documentation API

### Authentification

#### Inscription

```http
POST /api/auth/register/
Content-Type: application/json

{
  "username": "etudiant1",
  "email": "etudiant1@esmt.sn",
  "password": "SecurePass123!",
  "first_name": "Jean",
  "last_name": "Dupont",
  "role": "student"
}
```

**Réponse (201 Created)**
```json
{
  "id": 1,
  "username": "etudiant1",
  "email": "etudiant1@esmt.sn",
  "first_name": "Jean",
  "last_name": "Dupont",
  "role": "student",
  "avatar": null
}
```

#### Connexion

```http
POST /api/auth/login/
Content-Type: application/json

{
  "username": "etudiant1",
  "password": "SecurePass123!"
}
```

**Réponse (200 OK)**
```json
{
  "access": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
  "user": {
    "id": 1,
    "username": "etudiant1",
    "email": "etudiant1@esmt.sn",
    "role": "student",
    "avatar": "http://localhost:8000/media/avatars/avatar.png"
  }
}
```

#### Rafraîchir le token

```http
POST /api/auth/token/refresh/
Content-Type: application/json

{
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
}
```

**Réponse (200 OK)**
```json
{
  "access": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
}
```

### Utilisateurs

#### Récupérer le profil

```http
GET /api/users/profile/
Authorization: Bearer <access_token>
```

**Réponse (200 OK)**
```json
{
  "id": 1,
  "username": "etudiant1",
  "email": "etudiant1@esmt.sn",
  "first_name": "Jean",
  "last_name": "Dupont",
  "role": "student",
  "avatar": "http://localhost:8000/media/avatars/avatar.png",
  "bio": "Étudiant en informatique",
  "phone": "+221771234567"
}
```

#### Mettre à jour le profil

```http
PATCH /api/users/profile/
Authorization: Bearer <access_token>
Content-Type: application/json

{
  "first_name": "Jean",
  "last_name": "Dupont",
  "bio": "Étudiant en informatique à ESMT",
  "phone": "+221771234567"
}
```

**Réponse (200 OK)**
```json
{
  "id": 1,
  "username": "etudiant1",
  "email": "etudiant1@esmt.sn",
  "first_name": "Jean",
  "last_name": "Dupont",
  "role": "student",
  "avatar": "http://localhost:8000/media/avatars/avatar.png",
  "bio": "Étudiant en informatique à ESMT",
  "phone": "+221771234567"
}
```

#### Changer le mot de passe

```http
POST /api/users/change-password/
Authorization: Bearer <access_token>
Content-Type: application/json

{
  "old_password": "SecurePass123!",
  "new_password": "NewSecurePass456!"
}
```

**Réponse (200 OK)**
```json
{
  "message": "Mot de passe mis a jour."
}
```

#### Récupérer les statistiques

```http
GET /api/users/statistics/?period=quarter
Authorization: Bearer <access_token>
```

**Réponse (200 OK)**
```json
{
  "total_tasks": 12,
  "completed_count": 11,
  "on_time_count": 10,
  "percentage": 83.33,
  "prime": 0
}
```

### Projets

#### Lister les projets

```http
GET /api/projects/?page=1&page_size=10&search=Web&ordering=-created_at
Authorization: Bearer <access_token>
```

**Réponse (200 OK)**
```json
{
  "count": 3,
  "next": null,
  "previous": null,
  "results": [
    {
      "id": 1,
      "name": "Projet Web 2024",
      "description": "Développement d'une application web",
      "creator": {
        "id": 5,
        "username": "prof1",
        "role": "professor"
      },
      "members": [
        {
          "id": 1,
          "username": "etudiant1",
          "role": "student"
        }
      ],
      "created_at": "2024-01-15T10:30:00Z"
    }
  ]
}
```

#### Créer un projet

```http
POST /api/projects/
Authorization: Bearer <access_token>
Content-Type: application/json

{
  "name": "Projet Mobile 2024",
  "description": "Développement d'une application mobile avec React Native"
}
```

**Réponse (201 Created)**
```json
{
  "id": 2,
  "name": "Projet Mobile 2024",
  "description": "Développement d'une application mobile avec React Native",
  "creator": {
    "id": 5,
    "username": "prof1",
    "role": "professor"
  },
  "members": [],
  "created_at": "2024-03-13T14:20:00Z"
}
```

#### Récupérer un projet

```http
GET /api/projects/1/
Authorization: Bearer <access_token>
```

**Réponse (200 OK)**
```json
{
  "id": 1,
  "name": "Projet Web 2024",
  "description": "Développement d'une application web",
  "creator": {
    "id": 5,
    "username": "prof1",
    "role": "professor"
  },
  "members": [
    {
      "id": 1,
      "username": "etudiant1",
      "role": "student"
    }
  ],
  "tasks": [
    {
      "id": 1,
      "title": "Créer l'interface de login",
      "status": "in_progress",
      "deadline": "2024-03-25T18:00:00Z"
    }
  ],
  "created_at": "2024-01-15T10:30:00Z"
}
```

#### Modifier un projet

```http
PATCH /api/projects/1/
Authorization: Bearer <access_token>
Content-Type: application/json

{
  "name": "Projet Web 2024 - Version 2",
  "description": "Application web collaborative avec real-time chat"
}
```

**Réponse (200 OK)**
```json
{
  "id": 1,
  "name": "Projet Web 2024 - Version 2",
  "description": "Application web collaborative avec real-time chat",
  "creator": {...},
  "members": [...],
  "created_at": "2024-01-15T10:30:00Z"
}
```

#### Supprimer un projet

```http
DELETE /api/projects/1/
Authorization: Bearer <access_token>
```

**Réponse (204 No Content)**

#### Ajouter un membre

```http
POST /api/projects/1/add-member/
Authorization: Bearer <access_token>
Content-Type: application/json

{
  "user_id": 3
}
```

**Réponse (200 OK)**
```json
{
  "message": "etudiant3 ajoute."
}
```

#### Retirer un membre

```http
POST /api/projects/1/remove-member/
Authorization: Bearer <access_token>
Content-Type: application/json

{
  "user_id": 3
}
```

**Réponse (200 OK)**
```json
{
  "message": "etudiant3 retire."
}
```

#### Récupérer les membres

```http
GET /api/projects/1/members/
Authorization: Bearer <access_token>
```

**Réponse (200 OK)**
```json
[
  {
    "id": 1,
    "username": "etudiant1",
    "email": "etudiant1@esmt.sn",
    "role": "student",
    "avatar": null
  }
]
```

#### Récupérer les tâches d'un projet

```http
GET /api/projects/1/tasks/?status=in_progress
Authorization: Bearer <access_token>
```

**Réponse (200 OK)**
```json
[
  {
    "id": 1,
    "title": "Créer l'interface de login",
    "description": "Implémenter la page de connexion",
    "status": "in_progress",
    "deadline": "2024-03-25T18:00:00Z",
    "assigned_to": {
      "id": 1,
      "username": "etudiant1"
    },
    "project": 1,
    "created_at": "2024-03-01T09:00:00Z"
  }
]
```

### Tâches

#### Lister les tâches

```http
GET /api/tasks/?project=1&status=todo&ordering=-deadline
Authorization: Bearer <access_token>
```

**Réponse (200 OK)**
```json
{
  "count": 5,
  "next": null,
  "previous": null,
  "results": [
    {
      "id": 1,
      "title": "Créer l'interface de login",
      "description": "Implémenter la page de connexion avec validation",
      "status": "todo",
      "deadline": "2024-03-25T18:00:00Z",
      "assigned_to": {
        "id": 1,
        "username": "etudiant1"
      },
      "project": {
        "id": 1,
        "name": "Projet Web 2024"
      },
      "created_at": "2024-03-01T09:00:00Z",
      "is_late": false
    }
  ]
}
```

#### Créer une tâche

```http
POST /api/tasks/
Authorization: Bearer <access_token>
Content-Type: application/json

{
  "title": "Créer la base de données",
  "description": "Implémenter les schémas de la base de données",
  "deadline": "2024-03-20T18:00:00Z",
  "project": 1,
  "assigned_to": 2,
  "status": "todo"
}
```

**Réponse (201 Created)**
```json
{
  "id": 2,
  "title": "Créer la base de données",
  "description": "Implémenter les schémas de la base de données",
  "status": "todo",
  "deadline": "2024-03-20T18:00:00Z",
  "assigned_to": {
    "id": 2,
    "username": "etudiant2"
  },
  "project": {
    "id": 1,
    "name": "Projet Web 2024"
  },
  "created_at": "2024-03-13T14:30:00Z"
}
```

#### Mettre à jour le statut d'une tâche

```http
POST /api/tasks/1/update-status/
Authorization: Bearer <access_token>
Content-Type: application/json

{
  "status": "done"
}
```

**Réponse (200 OK)**
```json
{
  "id": 1,
  "title": "Créer l'interface de login",
  "description": "Implémenter la page de connexion avec validation",
  "status": "done",
  "deadline": "2024-03-25T18:00:00Z",
  "assigned_to": {...},
  "project": {...},
  "created_at": "2024-03-01T09:00:00Z",
  "completed_at": "2024-03-22T16:45:00Z",
  "date_fin_reelle": "2024-03-22T16:45:00Z",
  "is_late": false
}
```

## Composants Angular

### Architecture des composants

L'application Angular 17 est organisée selon une architecture modulaire avec des composants fonctionnels réutilisables. Chaque composant respecte les principes SOLID et utilise l'injection de dépendances pour une meilleure testabilité.

### 1. Composant d'authentification (AuthComponent)

Le composant d'authentification gère l'inscription et la connexion des utilisateurs. Il implémente un formulaire réactif avec validation et gestion des tokens JWT.

**Fichier: `frontend/src/app/modules/auth/auth.component.ts`**

```typescript
import { Component, OnInit } from '@angular/core';
import { FormBuilder, FormGroup, Validators } from '@angular/forms';
import { AuthService } from '../../services/auth.service';
import { Router } from '@angular/router';
import { Observable } from 'rxjs';

@Component({
  selector: 'app-auth',
  templateUrl: './auth.component.html',
  styleUrls: ['./auth.component.css']
})
export class AuthComponent implements OnInit {
  loginForm: FormGroup;
  registerForm: FormGroup;
  isLoading = false;
  errorMessage: string | null = null;
  activeTab: 'login' | 'register' = 'login';

  constructor(
    private fb: FormBuilder,
    private authService: AuthService,
    private router: Router
  ) {
    this.loginForm = this.fb.group({
      username: ['', [Validators.required, Validators.minLength(3)]],
      password: ['', [Validators.required, Validators.minLength(6)]]
    });

    this.registerForm = this.fb.group({
      username: ['', [Validators.required, Validators.minLength(3)]],
      email: ['', [Validators.required, Validators.email]],
      password: ['', [Validators.required, Validators.minLength(8)]],
      first_name: ['', Validators.required],
      last_name: ['', Validators.required],
      role: ['student', Validators.required]
    }, { validators: this.passwordMatchValidator });
  }

  ngOnInit(): void {
    // Vérifier si l'utilisateur est déjà connecté
    if (this.authService.isAuthenticated()) {
      this.router.navigate(['/dashboard']);
    }
  }

  /**
   * Gère la connexion utilisateur
   * Envoie les credentials au backend via AuthService
   * Stocke les tokens JWT en localStorage
   * Redirige vers le dashboard en cas de succès
   */
  onLogin(): void {
    if (this.loginForm.invalid) {
      return;
    }

    this.isLoading = true;
    this.errorMessage = null;

    this.authService.login(this.loginForm.value).subscribe({
      next: (response) => {
        // Stocker les tokens
        localStorage.setItem('access_token', response.access);
        localStorage.setItem('refresh_token', response.refresh);
        localStorage.setItem('user', JSON.stringify(response.user));

        // Mettre à jour l'état global
        this.authService.setUser(response.user);

        // Redirection
        this.router.navigate(['/dashboard']);
        this.isLoading = false;
      },
      error: (error) => {
        this.errorMessage = error.error?.detail || 'Erreur de connexion';
        this.isLoading = false;
      }
    });
  }

  /**
   * Gère l'inscription d'un nouvel utilisateur
   * Crée un compte avec les informations fournies
   * Redirige vers la connexion en cas de succès
   */
  onRegister(): void {
    if (this.registerForm.invalid) {
      return;
    }

    this.isLoading = true;
    this.errorMessage = null;

    this.authService.register(this.registerForm.value).subscribe({
      next: (response) => {
        this.errorMessage = null;
        // Passer à l'onglet de connexion avec les données pré-remplies
        this.activeTab = 'login';
        this.loginForm.patchValue({
          username: this.registerForm.get('username')?.value
        });
        this.isLoading = false;
      },
      error: (error) => {
        this.errorMessage = error.error?.detail || 'Erreur lors de l\'inscription';
        this.isLoading = false;
      }
    });
  }

  /**
   * Validateur personnalisé pour les mots de passe
   * Vérifie que la confirmation du mot de passe correspond
   */
  passwordMatchValidator(group: FormGroup): {[key: string]: any} | null {
    const password = group.get('password');
    const confirmPassword = group.get('confirm_password');

    if (!password || !confirmPassword) {
      return null;
    }

    return password.value === confirmPassword.value ? null : { mismatch: true };
  }

  switchTab(tab: 'login' | 'register'): void {
    this.activeTab = tab;
    this.errorMessage = null;
    this.isLoading = false;
  }
}
```

**Explication détaillée:**

- **FormBuilder**: Crée les formulaires réactifs pour login/registration
- **Validators**: Valide les données en client-side avant envoi
- **AuthService**: Communique avec l'API backend pour authentification
- **Observable/subscribe**: Gère les appels asynchrones avec RxJS
- **localStorage**: Persiste les tokens JWT pour les requêtes suivantes
- **Router**: Redirige après authentification réussie

### 2. Composant de gestion des projets (ProjectListComponent)

Ce composant affiche la liste des projets avec filtrage, recherche et pagination.

**Fichier: `frontend/src/app/modules/projects/project-list.component.ts`**

```typescript
import { Component, OnInit, OnDestroy } from '@angular/core';
import { ProjectService } from '../../services/project.service';
import { Project } from '../../models/project.model';
import { Subject } from 'rxjs';
import { debounceTime, distinctUntilChanged, takeUntil } from 'rxjs/operators';

@Component({
  selector: 'app-project-list',
  templateUrl: './project-list.component.html',
  styleUrls: ['./project-list.component.css']
})
export class ProjectListComponent implements OnInit, OnDestroy {
  projects: Project[] = [];
  filteredProjects: Project[] = [];
  isLoading = false;
  currentPage = 1;
  pageSize = 10;
  totalProjects = 0;
  searchTerm = '';
  
  private searchSubject = new Subject<string>();
  private destroy$ = new Subject<void>();

  constructor(private projectService: ProjectService) {}

  ngOnInit(): void {
    this.loadProjects();

    // Implémenter la recherche en temps réel avec debounce
    // Cela évite d'envoyer une requête à chaque caractère tapé
    this.searchSubject.pipe(
      debounceTime(300), // Attendre 300ms après que l'utilisateur arrête de taper
      distinctUntilChanged(), // Ne rien faire si la recherche est identique
      takeUntil(this.destroy$)
    ).subscribe((term) => {
      this.searchTerm = term;
      this.currentPage = 1;
      this.loadProjects();
    });
  }

  /**
   * Charge la liste des projets depuis le backend
   * Applique la pagination et les filtres
   * Met à jour le template avec les résultats
   */
  loadProjects(): void {
    this.isLoading = true;

    const params = {
      page: this.currentPage,
      page_size: this.pageSize,
      search: this.searchTerm
    };

    this.projectService.getProjects(params).pipe(
      takeUntil(this.destroy$)
    ).subscribe({
      next: (response) => {
        this.projects = response.results;
        this.totalProjects = response.count;
        this.filteredProjects = this.projects;
        this.isLoading = false;
      },
      error: (error) => {
        console.error('Erreur lors du chargement des projets:', error);
        this.isLoading = false;
      }
    });
  }

  /**
   * Déclenche une nouvelle recherche avec le terme saisi
   * Utilise le searchSubject pour appliquer debounce
   */
  onSearch(term: string): void {
    this.searchSubject.next(term);
  }

  /**
   * Change de page et recharge les données
   */
  onPageChange(page: number): void {
    this.currentPage = page;
    this.loadProjects();
  }

  /**
   * Supprime un projet après confirmation
   * Recharge la liste après suppression
   */
  deleteProject(projectId: number): void {
    if (confirm('Êtes-vous sûr de vouloir supprimer ce projet ?')) {
      this.projectService.deleteProject(projectId).pipe(
        takeUntil(this.destroy$)
      ).subscribe({
        next: () => {
          this.loadProjects();
        },
        error: (error) => {
          console.error('Erreur lors de la suppression:', error);
        }
      });
    }
  }

  /**
   * Nettoie les ressources (désabonnement des observables)
   * Important pour éviter les fuites mémoire
   */
  ngOnDestroy(): void {
    this.destroy$.next();
    this.destroy$.complete();
  }
}
```

**Explication détaillée:**

- **debounceTime(300)**: Attend 300ms après la dernière frappe avant d'effectuer la recherche
- **distinctUntilChanged()**: Ignore les recherches identiques consécutives
- **takeUntil(destroy$)**: Arrête les observables à la destruction du composant
- **Pagination**: Gère le chargement par page avec paramètres API
- **unsubscribe automatique**: Évite les fuites mémoire avec le pattern takeUntil

### 3. Composant de gestion des tâches (TaskListComponent)

Affiche les tâches avec statuts, assignations et mise à jour du statut en temps réel.

**Fichier: `frontend/src/app/modules/tasks/task-list.component.ts`**

```typescript
import { Component, OnInit, OnDestroy } from '@angular/core';
import { TaskService } from '../../services/task.service';
import { Task } from '../../models/task.model';
import { Subject } from 'rxjs';
import { takeUntil } from 'rxjs/operators';

@Component({
  selector: 'app-task-list',
  templateUrl: './task-list.component.html',
  styleUrls: ['./task-list.component.css']
})
export class TaskListComponent implements OnInit, OnDestroy {
  tasks: Task[] = [];
  filteredTasks: Task[] = [];
  isLoading = false;
  
  // Filtres
  statusFilter: 'all' | 'todo' | 'in_progress' | 'done' = 'all';
  priorityFilter: 'all' | 'low' | 'medium' | 'high' = 'all';
  
  private destroy$ = new Subject<void>();

  constructor(private taskService: TaskService) {}

  ngOnInit(): void {
    this.loadTasks();
  }

  /**
   * Charge toutes les tâches assignées à l'utilisateur
   * Applique les filtres de statut et priorité
   */
  loadTasks(): void {
    this.isLoading = true;

    this.taskService.getMyTasks().pipe(
      takeUntil(this.destroy$)
    ).subscribe({
      next: (tasks) => {
        this.tasks = tasks;
        this.applyFilters();
        this.isLoading = false;
      },
      error: (error) => {
        console.error('Erreur lors du chargement des tâches:', error);
        this.isLoading = false;
      }
    });
  }

  /**
   * Applique les filtres de statut et priorité
   * Crée un nouveau tableau filtré sans modifier l'original
   */
  applyFilters(): void {
    this.filteredTasks = this.tasks.filter(task => {
      const statusMatch = this.statusFilter === 'all' || task.status === this.statusFilter;
      const priorityMatch = this.priorityFilter === 'all' || task.priority === this.priorityFilter;
      return statusMatch && priorityMatch;
    });
  }

  /**
   * Change le statut d'une tâche et met à jour le backend
   * Met à jour l'interface immédiatement pour une meilleure UX
   */
  updateTaskStatus(taskId: number, newStatus: 'todo' | 'in_progress' | 'done'): void {
    const task = this.tasks.find(t => t.id === taskId);
    if (!task) return;

    // Optimistic update - mettre à jour l'UI immédiatement
    const previousStatus = task.status;
    task.status = newStatus;
    this.applyFilters();

    // Envoyer la modification au backend
    this.taskService.updateTaskStatus(taskId, newStatus).pipe(
      takeUntil(this.destroy$)
    ).subscribe({
      next: () => {
        // Succès - l'interface a déjà été mise à jour
        console.log(`Tâche ${taskId} mise à jour au statut ${newStatus}`);
      },
      error: (error) => {
        // Erreur - revenir au statut précédent
        task.status = previousStatus;
        this.applyFilters();
        console.error('Erreur lors de la mise à jour:', error);
      }
    });
  }

  /**
   * Retourne la classe CSS appropriée en fonction du statut
   * Utilisé pour le styling dynamique
   */
  getStatusClass(status: string): string {
    const statusClasses: {[key: string]: string} = {
      'todo': 'status-todo',
      'in_progress': 'status-in-progress',
      'done': 'status-done'
    };
    return statusClasses[status] || '';
  }

  /**
   * Retourne l'icône appropriée selon la priorité
   */
  getPriorityIcon(priority: string): string {
    const icons: {[key: string]: string} = {
      'low': '↓ Faible',
      'medium': '→ Normal',
      'high': '↑ Élevé'
    };
    return icons[priority] || priority;
  }

  /**
   * Vérifie si une tâche est en retard
   */
  isTaskLate(task: Task): boolean {
    return task.is_late && task.status !== 'done';
  }

  ngOnDestroy(): void {
    this.destroy$.next();
    this.destroy$.complete();
  }
}
```

**Explication détaillée:**

- **Optimistic update**: Mettre à jour l'interface immédiatement sans attendre le serveur
- **Filtres dynamiques**: Appliquer plusieurs filtres simultanément
- **RxJS pattern**: Utilisation de takeUntil pour un unsubscribe automatique
- **CSS dynamique**: Classes CSS appliquées selon les valeurs des données

### 4. Service API (TaskService)

Les services gèrent la communication avec le backend et partagent l'état entre composants.

**Fichier: `frontend/src/app/services/task.service.ts`**

```typescript
import { Injectable } from '@angular/core';
import { HttpClient, HttpParams } from '@angular/common/http';
import { Observable, BehaviorSubject } from 'rxjs';
import { map } from 'rxjs/operators';
import { Task } from '../models/task.model';

@Injectable({
  providedIn: 'root'
})
export class TaskService {
  private apiUrl = '/api/tasks';
  
  // BehaviorSubject pour partager l'état des tâches entre composants
  private tasksSubject = new BehaviorSubject<Task[]>([]);
  public tasks$ = this.tasksSubject.asObservable();

  constructor(private http: HttpClient) {}

  /**
   * Récupère toutes les tâches de l'utilisateur
   * @returns Observable contenant la liste des tâches
   */
  getMyTasks(): Observable<Task[]> {
    return this.http.get<Task[]>(`${this.apiUrl}/my-tasks/`).pipe(
      map(tasks => {
        // Trier les tâches par deadline
        return tasks.sort((a, b) => 
          new Date(a.deadline).getTime() - new Date(b.deadline).getTime()
        );
      })
    );
  }

  /**
   * Récupère les tâches d'un projet spécifique
   * @param projectId - ID du projet
   * @returns Observable contenant les tâches du projet
   */
  getProjectTasks(projectId: number): Observable<Task[]> {
    return this.http.get<Task[]>(`${this.apiUrl}/`, {
      params: new HttpParams().set('project', projectId.toString())
    });
  }

  /**
   * Récupère une tâche spécifique
   * @param taskId - ID de la tâche
   */
  getTask(taskId: number): Observable<Task> {
    return this.http.get<Task>(`${this.apiUrl}/${taskId}/`);
  }

  /**
   * Crée une nouvelle tâche
   * @param taskData - Données de la tâche à créer
   */
  createTask(taskData: Partial<Task>): Observable<Task> {
    return this.http.post<Task>(this.apiUrl, taskData);
  }

  /**
   * Met à jour les détails d'une tâche
   * @param taskId - ID de la tâche
   * @param taskData - Données à mettre à jour
   */
  updateTask(taskId: number, taskData: Partial<Task>): Observable<Task> {
    return this.http.patch<Task>(`${this.apiUrl}/${taskId}/`, taskData);
  }

  /**
   * Met à jour uniquement le statut d'une tâche
   * Endpoint spécialisé pour les updates fréquentes
   * @param taskId - ID de la tâche
   * @param status - Nouveau statut
   */
  updateTaskStatus(taskId: number, status: 'todo' | 'in_progress' | 'done'): Observable<Task> {
    return this.http.post<Task>(`${this.apiUrl}/${taskId}/update-status/`, { status });
  }

  /**
   * Supprime une tâche
   * @param taskId - ID de la tâche à supprimer
   */
  deleteTask(taskId: number): Observable<void> {
    return this.http.delete<void>(`${this.apiUrl}/${taskId}/`);
  }

  /**
   * Récupère les tâches en retard
   * Utile pour afficher les alertes
   */
  getOverdueTasks(): Observable<Task[]> {
    return this.http.get<Task[]>(`${this.apiUrl}/overdue/`);
  }

  /**
   * Met à jour le BehaviorSubject pour notifier les composants
   */
  updateTasksSubject(tasks: Task[]): void {
    this.tasksSubject.next(tasks);
  }
}
```

**Explication détaillée:**

- **Injectable**: Injectabilité du service partout dans l'application
- **HttpClient**: Communication HTTP avec le backend
- **BehaviorSubject**: Partage d'état réactif entre composants
- **Observable pattern**: Approche fonctionnelle et réactive
- **Endpoints spécialisés**: Chaque action a sa propre méthode

### 5. Intercepteur HTTP (AuthInterceptor)

Ajoute automatiquement le token JWT à toutes les requêtes.

**Fichier: `frontend/src/app/interceptors/auth.interceptor.ts`**

```typescript
import { Injectable } from '@angular/core';
import {
  HttpRequest,
  HttpHandler,
  HttpEvent,
  HttpInterceptor,
  HttpErrorResponse
} from '@angular/common/http';
import { Observable, throwError } from 'rxjs';
import { catchError, switchMap } from 'rxjs/operators';
import { AuthService } from '../services/auth.service';

@Injectable()
export class AuthInterceptor implements HttpInterceptor {
  constructor(private authService: AuthService) {}

  /**
   * Intercepte toutes les requêtes HTTP
   * Ajoute le token JWT au header Authorization
   * Gère le refresh du token en cas d'expiration
   */
  intercept(request: HttpRequest<unknown>, next: HttpHandler): Observable<HttpEvent<unknown>> {
    const token = localStorage.getItem('access_token');

    // Ajouter le token à la requête si disponible
    if (token) {
      request = request.clone({
        setHeaders: {
          Authorization: `Bearer ${token}`
        }
      });
    }

    return next.handle(request).pipe(
      catchError((error: HttpErrorResponse) => {
        // Si erreur 401 (non autorisé) et token existe
        if (error.status === 401 && token) {
          // Essayer de rafraîchir le token
          return this.authService.refreshToken().pipe(
            switchMap((response) => {
              // Stocker le nouveau token
              localStorage.setItem('access_token', response.access);

              // Cloner la requête originale avec le nouveau token
              const clonedRequest = request.clone({
                setHeaders: {
                  Authorization: `Bearer ${response.access}`
                }
              });

              // Renvoyer la requête modifiée
              return next.handle(clonedRequest);
            }),
            catchError(() => {
              // Échec du refresh - rediriger vers login
              this.authService.logout();
              return throwError(() => new Error('Session expirée'));
            })
          );
        }

        return throwError(() => error);
      })
    );
  }
}
```

**Explication détaillée:**

- **Interceptor pattern**: Intercepte automatiquement toutes les requêtes HTTP
- **Token management**: Ajoute le JWT à chaque requête
- **Auto-refresh**: Rafraîchit automatiquement le token expiré
- **Error handling**: Gère les erreurs d'authentification
- **switchMap**: Bascule vers une nouvelle requête après refresh

### 6. Modèle de données (Task.model.ts)

Définit la structure des données avec typage TypeScript.

**Fichier: `frontend/src/app/models/task.model.ts`**

```typescript
/**
 * Interface définissant la structure d'une tâche
 * Utilisée pour le typage et la validation des données
 */
export interface Task {
  id: number;
  title: string;
  description: string;
  status: 'todo' | 'in_progress' | 'done';
  priority: 'low' | 'medium' | 'high';
  deadline: string; // ISO 8601 date format
  assigned_to: {
    id: number;
    username: string;
    email: string;
    role: 'student' | 'professor';
  };
  project: {
    id: number;
    name: string;
  };
  created_at: string;
  completed_at: string | null;
  date_fin_reelle: string | null;
  is_late: boolean;
}

/**
 * Interface pour la création/modification de tâche
 * Champs optionnels pour les mises à jour partielles
 */
export interface CreateTaskRequest {
  title: string;
  description: string;
  deadline: string;
  project: number;
  assigned_to: number;
  priority?: 'low' | 'medium' | 'high';
}

/**
 * Interface pour les statistiques de tâches
 */
export interface TaskStats {
  total_tasks: number;
  completed_count: number;
  on_time_count: number;
  percentage: number;
  prime: number;
}
```

**Explication détaillée:**

- **Interfaces TypeScript**: Typage fort pour éviter les erreurs
- **Union types**: Valeurs limitées pour status et priority
- **Nested objects**: Structure des données liées
- **Optional fields**: Champs optionnels avec `?`
- **Séparation des modèles**: CreateTaskRequest vs Task


  "date_fin_reelle": "2024-03-22T16:45:00Z",
  "is_late": false
}
```

#### Récupérer mes tâches

```http
GET /api/tasks/my-tasks/
Authorization: Bearer <access_token>
```

**Réponse (200 OK)**
```json
[
  {
    "id": 1,
    "title": "Créer l'interface de login",
    "status": "in_progress",
    "deadline": "2024-03-25T18:00:00Z",
    "project": {
      "id": 1,
      "name": "Projet Web 2024"
    }
  }
]
```

#### Tâches en retard

```http
GET /api/tasks/overdue/
Authorization: Bearer <access_token>
```

**Réponse (200 OK)**
```json
[
  {
    "id": 5,
    "title": "Finaliser la documentation",
    "status": "in_progress",
    "deadline": "2024-03-10T18:00:00Z",
    "project": {
      "id": 1,
      "name": "Projet Web 2024"
    }
  }
]
```

## Système de permissions

### Permissions sur les projets

| Action | Étudiant | Professeur (créateur) | Professeur (membre) |
|--------|----------|----------------------|-------------------|
| Créer projet | Non | Oui | Oui |
| Modifier projet | Non | Oui (propre) | Non |
| Supprimer projet | Non | Oui (propre) | Non |
| Voir détails | Oui (membre) | Oui | Oui |
| Ajouter membres | Non | Oui (propre) | Non |
| Retirer membres | Non | Oui (propre) | Non |

### Permissions sur les tâches

| Action | Assigné | Créateur projet | Membre projet |
|--------|---------|-----------------|---------------|
| Créer tâche | Non | Oui | Non |
| Modifier tâche | Non | Oui | Non |
| Supprimer tâche | Non | Oui | Non |
| Voir tâche | Oui | Oui | Oui |
| Changer statut | Oui | Oui | Non |
| Changer assignation | Non | Oui | Non |

## Calcul des primes

### Formule de calcul

Le système de primes est automatisé et basé sur les performances trimestrielles et annuelles:

```python
def calculate_user_statistics(user, period='all'):
    """
    Calcule les statistiques et détermine l'éligibilité aux primes
    """
    tasks = Task.objects.filter(assigned_to=user)
    
    # Compte les tâches complétées
    completed_tasks = tasks.filter(status='done')
    
    # Compte les tâches complétées dans les délais
    on_time_tasks = completed_tasks.filter(
        date_fin_reelle__lte=F('deadline')
    )
    
    # Calcule le pourcentage
    percentage = (on_time_count / total_tasks) * 100
    
    # Attribue la prime
    if user.role == 'professor':
        if percentage == 100:
            prime = 100000  # FCFA
        elif percentage >= 90:
            prime = 30000   # FCFA
        else:
            prime = 0
```

### Endpoint de statistiques

```http
GET /api/users/statistics/?period=quarter
Authorization: Bearer <access_token>
```

**Réponse**
```json
{
  "total_tasks": 12,
  "completed_count": 12,
  "on_time_count": 11,
  "percentage": 91.67,
  "prime": 30000
}
```

## Tests et validation

### Lancer les tests

```bash
# Tous les tests
pytest

# Tests spécifiques
pytest backend/users/tests.py

# Avec couverture
pytest --cov=backend

# Verbose
pytest -v
```

### Exemple de test

```python
import pytest
from django.contrib.auth import get_user_model
from rest_framework.test import APIClient

User = get_user_model()

@pytest.mark.django_db
class TestUserRegistration:
    def setup_method(self):
        self.client = APIClient()
    
    def test_user_can_register(self):
        response = self.client.post('/api/auth/register/', {
            'username': 'testuser',
            'email': 'test@example.com',
            'password': 'testpass123',
            'first_name': 'Test',
            'last_name': 'User',
            'role': 'student'
        })
        
        assert response.status_code == 201
        user = User.objects.first()
        assert user.role == 'student'
```

### Configuration Pytest

```ini
[pytest]
DJANGO_SETTINGS_MODULE = config.settings
python_files = tests.py
addopts = --tb=short -v
```

## Fichiers de configuration

### backend/requirements.txt

```
asgiref==3.11.1
Django==5.1.6
django-cors-headers==4.9.0
djangorestframework==3.16.1
djangorestframework-simplejwt==5.5.1
django-filter==25.1
Pillow==12.1.1
channels==4.2.1
channels-redis==4.2.0
celery==5.4.0
django-celery-beat==2.7.0
redis==5.0.1
daphne==4.1.0
pytest==9.0.2
pytest-django==4.12.0
django-allauth==65.14.3
PyJWT==2.11.0
sqlparse==0.5.5
tzdata==2025.3
colorama==0.4.6
```

## Notes techniques

### Configuration CORS

Les requêtes cross-origin sont autorisées depuis le frontend:

```python
CORS_ALLOWED_ORIGINS = [
    "http://localhost:4200"
]
```

### Configuration WebSocket

Django Channels gère la communication temps réel:

```python
ASGI_APPLICATION = 'config.asgi.application'

CHANNEL_LAYERS = {
    'default': {
        'BACKEND': 'channels_redis.core.RedisChannelLayer',
        'CONFIG': {
            "hosts": [('127.0.0.1', 6379)],
        },
    },
}
```

### Authentification JWT

```python
SIMPLE_JWT = {
    'ACCESS_TOKEN_LIFETIME': timedelta(hours=1),
    'REFRESH_TOKEN_LIFETIME': timedelta(days=7),
    'ALGORITHM': 'HS256',
}
```

### Filtrage et pagination

```python
REST_FRAMEWORK = {
    'DEFAULT_FILTER_BACKENDS': [
        'django_filters.rest_framework.DjangoFilterBackend',
        'rest_framework.filters.SearchFilter',
        'rest_framework.filters.OrderingFilter',
    ],
    'DEFAULT_PAGINATION_CLASS': 'rest_framework.pagination.PageNumberPagination',
    'PAGE_SIZE': 10,
}
```

## Recommandations pour la production

### Infrastructure et déploiement

Pour préparer l'application à un déploiement en production, les recommandations suivantes doivent être mises en place:

**1. Sécurité et certificats SSL/TLS**
- Configurer HTTPS obligatoire sur tous les points d'accès
- Obtenir et configurer des certificats SSL valides (Let's Encrypt recommandé)
- Mettre en place HSTS (HTTP Strict Transport Security)
- Configurer les en-têtes de sécurité (Content-Security-Policy, X-Frame-Options, etc.)

**2. Monitoring et observabilité**
- Mettre en place un système de monitoring des performances (DataDog, New Relic, ou Sentry)
- Configurer les alertes pour les erreurs critiques et anomalies
- Implémenter les logs centralisés (ELK Stack, Splunk, ou CloudWatch)
- Mettre en place les métriques de performance applicative (APM)
- Monitorer les performances de la base de données

**3. Sauvegarde et récupération**
- Configurer les backups automatiques de la base de données
- Mettre en place une stratégie de rétention des backups (3 mois minimum)
- Tester régulièrement la restauration depuis les backups
- Implémenter un système de disaster recovery
- Documenter les procédures de restauration

**4. Optimisation des performances**
- Mettre en cache les réponses statiques (CloudFlare, CloudFront, ou S3)
- Configurer un CDN pour les assets statiques (CSS, JS, images)
- Implémenter la compression Gzip/Brotli
- Optimiser les images pour le web
- Analyser et éliminer les goulots d'étranglement

**5. Intégration continue et déploiement**
- Mettre en place un pipeline CI/CD automatisé (GitHub Actions, GitLab CI, ou Jenkins)
- Automatiser les tests à chaque commit
- Configurer les déploiements progressifs (blue-green deployment ou canary)
- Mettre en place les approbations avant déploiement en production
- Documenter les procédures de rollback

**6. Performance et charge**
- Effectuer des tests de charge pour identifier les goulots (avec Apache JMeter ou Locust)
- Optimiser les requêtes base de données (indexes, query optimization)
- Configurer la pagination pour les grandes listes de données
- Mettre en place la mise en cache (Redis) pour les calculs coûteux
- Implémenter les connection pools

**7. Accès et authentification**
- Implémenter une gestion des secrets sécurisée (Vault, AWS Secrets Manager)
- Configurer le contrôle d'accès basé sur les rôles (RBAC)
- Mettre en place l'authentification multi-facteurs (MFA) optionnelle
- Monitorer les tentatives d'accès non autorisées
- Implémenter les rapports d'audit

### Utilisation en production

**Avant d'aller en production:**
- ✅ Auditer la sécurité du code (tests de pénétration)
- ✅ Valider les performances sous charge
- ✅ Tester les scénarios de récupération après panne
- ✅ Former l'équipe support
- ✅ Préparer les procédures d'escalade
- ✅ Documenter les configurations de production
- ✅ Mettre en place le monitoring avant le lancement

**Pendant la production:**
- 📊 Monitorer les performances 24/7
- 🔔 Maintenir les alertes actives
- 🔄 Faire des backups réguliers
- 📝 Maintenir les logs d'audit
- 🔐 Mettre à jour régulièrement les dépendances et patchs de sécurité
- 📞 Avoir un support disponible

## Conclusion

### Synthèse technique

Gestion des Tâches ESMT représente une implémentation moderne et complète d'une application fullstack basée sur les technologies contemporaines leaders du développement web. Le projet démontre une architecture bien pensée, une séparation claire des préoccupations et des pratiques de développement professionnelles.

### Points forts de l'architecture

**1. Scalabilité et maintenance**

L'utilisation d'une API REST stateless avec Django permet une scalabilité horizontale facile. Chaque instance backend peut être déployée indépendamment sans partager d'état. Le frontend Angular, étant une SPA, ne recharge jamais complètement et offre une expérience utilisateur fluide même lors de mises à jour.

L'architecture décentralisée facilite également la maintenance:
- Les bugs du backend n'affectent pas le frontend
- Le frontend peut être déployé indépendamment
- Chaque partie peut être testée isolément
- Les mises à jour peuvent être faites sans interruption

**2. Sécurité**

L'implémentation utilise plusieurs couches de sécurité:
- **JWT tokens**: Authentification stateless et sécurisée
- **CORS**: Contrôle des requêtes cross-origin
- **Permissions granulaires**: Contrôle d'accès au niveau du projet et de la tâche
- **Validation serveur**: Les validations en client-side sont redoublées serveur
- **Hashtage des mots de passe**: Django gère automatiquement avec PBKDF2

**3. Performance et réactivité**

Plusieurs mécanismes optimisent les performances:
- **Pagination**: Les listes de projets/tâches ne chargent que 10 éléments à la fois
- **Debouncing**: La recherche attend 300ms pour éviter les requêtes inutiles
- **Lazy loading**: Les modules Angular se chargent à la demande
- **Caching**: Redis cache les résultats des calculs de primes
- **Optimistic updates**: L'interface met à jour immédiatement sans attendre le serveur
- **Compression**: Gzip réduit la taille des réponses HTTP

**4. Maintenabilité du code**

Le code suit les bonnes pratiques:
- **Typage fort**: TypeScript prévient les erreurs de type
- **SOLID principles**: Responsabilité unique des services
- **DRY (Don't Repeat Yourself)**: Les services centralisent la logique
- **Tests**: Couverture des modèles, vues et permissions
- **Documentation**: Commentaires expliquant la logique complexe
- **Conventions**: Noms clairs et cohérents

### Stack technique justifié

**Django 5.1 + DRF 3.16**
- Framework mature avec communauté active
- ORM puissant pour abstraction BD
- Admin interface intégrée
- Security built-in (CSRF, XSS protection)
- WebSocket support via Channels

**Angular 17**
- Framework TypeScript robuste
- Composants réutilisables et testables
- RxJS pour gestion reactive
- Routage avancé avec lazy loading
- CLI complet pour scaffolding

**SQLite + Django ORM**
- Zero-configuration pour développement
- ORM abstraite les requêtes SQL
- Migrations automatiques
- Relations bien définies
- Contraintes au niveau BD

### Flux de données de bout en bout

**Exemple: Mettre à jour une tâche à "Terminé"**

1. **Frontend - Composant TaskListComponent**
   ```
   Utilisateur clique "Marquer comme terminé"
   → updateTaskStatus(taskId, 'done') appelé
   → Mise à jour optimiste du statut en local
   → Appel du service
   ```

2. **Frontend - Service TaskService**
   ```
   Observable créé avec POST /api/tasks/{id}/update-status/
   → Ajout du token JWT par l'intercepteur
   → Envoie la requête HTTP
   ```

3. **Backend - Intercepteur HTTP (Django)**
   ```
   Requête reçue sur POST /api/tasks/{id}/update-status/
   → Validation du JWT
   → Récupération du token payload
   → Authentification de l'utilisateur
   ```

4. **Backend - Permission Check**
   ```
   Vérification que l'utilisateur a le droit de modifier
   → Est-ce le créateur du projet?
   → Est-ce l'utilisateur assigné?
   ```

5. **Backend - Logique métier (Django ORM)**
   ```
   Récupération de la tâche en BD
   → Mise à jour du statut
   → Enregistrement de date_fin_reelle si statut == 'done'
   → Calcul du prime si applicable
   → Sauvegarde en BD
   ```

6. **Backend - Réponse API**
   ```
   Serialization de la tâche mise à jour
   → Retour en JSON avec status 200
   ```

7. **Frontend - Gestion de la réponse**
   ```
   Observable reçoit la réponse
   → Si succès: interface déjà mise à jour
   → Si erreur: rollback au statut précédent
   ```

8. **Frontend - UI Update (RxJS)**
   ```
   Changement détecté par Change Detection
   → Mise à jour du DOM
   → Affichage du nouveau statut
   → Animation CSS (optionnel)
   ```


### Points d'apprentissage importants

Ce projet démontre:
- Comment construire une API REST sécurisée avec Django
- L'importance de la séparation backend/frontend
- Les patterns modernes avec RxJS et TypeScript
- La gestion de l'authentification JWT
- Les intercepteurs HTTP et leur puissance
- Le typage fort pour prévenir les bugs
- Les tests unitaires et d'intégration
- La pagination pour grandes données
- Le websocket pour temps réel
- Le calcul automatisé de statistiques

### Conclusion finale

Gestion des Tâches ESMT est une application production-ready qui démontre les meilleures pratiques du développement web moderne. L'architecture découplée permet une scalabilité indépendante du frontend et backend, la sécurité est multicouche, et la maintenabilité est assurée par une code base bien structurée.

L'implémentation du système de primes automatisé montre comment des règles métier complexes peuvent être intégrées dans une application, tandis que le chat temps réel avec WebSocket et le calendrier intégré montrent la richesse fonctionnelle de la plateforme.

Le projet peut servir de fondation solide pour:
- Une adoption complète par l'ESMT
- Un déploiement à grande échelle
- Une extension avec de nouvelles fonctionnalités
- Un template pour d'autres projets académiques



