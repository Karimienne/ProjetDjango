"""
Script pour creer des donnees de test completes pour ESMT Task Manager.
Execute avec: python create_test_data.py
"""

import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from users.models import User
from projects.models import Project
from tasks.models import Task
from notifications.models import Notification
from chat.models import ChatRoom, Message, DirectMessage
from calendar_app.models import CalendarEvent
from django.utils import timezone
from datetime import timedelta
import random


def create_test_data():
    print("Creation des donnees de test...")
    print("-" * 50)

    # Supprimer les anciennes donnees (sauf superuser)
    Notification.objects.all().delete()
    Task.objects.all().delete()
    Project.objects.all().delete()
    User.objects.filter(is_superuser=False).delete()

    # Creer admin si n'existe pas
    admin, created = User.objects.get_or_create(
        username='admin',
        defaults={
            'email': 'admin@esmt.sn',
            'role': 'professor',
            'is_staff': True,
            'is_superuser': True,
            'first_name': 'Admin',
            'last_name': 'ESMT'
        }
    )
    if created:
        admin.set_password('admin123')
        admin.save()
        print("[OK] Admin cree: admin / admin123")

    # Creer professeurs
    prof1 = User.objects.create_user(
        username='prof_diop',
        email='diop@esmt.sn',
        password='Test123!',
        role='professor',
        first_name='Amadou',
        last_name='Diop'
    )
    print("[OK] Professeur cree: prof_diop / Test123!")

    prof2 = User.objects.create_user(
        username='prof_sow',
        email='sow@esmt.sn',
        password='Test123!',
        role='professor',
        first_name='Mariama',
        last_name='Sow'
    )
    print("[OK] Professeur cree: prof_sow / Test123!")

    # Creer etudiants
    etu1 = User.objects.create_user(
        username='etudiant_ndiaye',
        email='ndiaye@esmt.sn',
        password='Test123!',
        role='student',
        first_name='Moussa',
        last_name='Ndiaye'
    )
    print("[OK] Etudiant cree: etudiant_ndiaye / Test123!")

    etu2 = User.objects.create_user(
        username='etudiant_fall',
        email='fall@esmt.sn',
        password='Test123!',
        role='student',
        first_name='Fatou',
        last_name='Fall'
    )
    print("[OK] Etudiant cree: etudiant_fall / Test123!")

    etu3 = User.objects.create_user(
        username='etudiant_ba',
        email='ba@esmt.sn',
        password='Test123!',
        role='student',
        first_name='Ibrahima',
        last_name='Ba'
    )
    print("[OK] Etudiant cree: etudiant_ba / Test123!")

    etu4 = User.objects.create_user(
        username='etudiant_diallo',
        email='diallo@esmt.sn',
        password='Test123!',
        role='student',
        first_name='Aissatou',
        last_name='Diallo'
    )
    print("[OK] Etudiant cree: etudiant_diallo / Test123!")

    etu5 = User.objects.create_user(
        username='etudiant_sy',
        email='sy@esmt.sn',
        password='Test123!',
        role='student',
        first_name='Oumar',
        last_name='Sy'
    )
    print("[OK] Etudiant cree: etudiant_sy / Test123!")

    print("-" * 50)

    now = timezone.now()
    all_students = [etu1, etu2, etu3, etu4, etu5]
    all_profs = [prof1, prof2]

    # =============================
    # PROJET 1: Application Mobile ESMT
    # =============================
    projet1 = Project.objects.create(
        name='Application Mobile ESMT',
        description='Developpement d\'une application mobile pour les etudiants de l\'ESMT permettant la consultation des emplois du temps et des notes.',
        creator=prof1
    )
    projet1.members.add(etu1, etu2, etu3)
    print("[OK] Projet cree: Application Mobile ESMT")

    Task.objects.create(
        title='Maquettes UI/UX',
        description='Creer les maquettes de l\'interface utilisateur avec Figma',
        project=projet1, assigned_to=etu1,
        deadline=now - timedelta(days=5),
        status='done', completed_at=now - timedelta(days=6),
        date_fin_reelle=now - timedelta(days=6)
    )
    Task.objects.create(
        title='Configuration React Native',
        description='Installer et configurer l\'environnement de developpement React Native',
        project=projet1, assigned_to=etu2,
        deadline=now + timedelta(days=3), status='in_progress'
    )
    Task.objects.create(
        title='API Backend',
        description='Developper les endpoints REST pour l\'application',
        project=projet1, assigned_to=prof1,
        deadline=now + timedelta(days=5), status='todo'
    )
    Task.objects.create(
        title='Tests unitaires',
        description='Ecrire les tests pour les composants principaux',
        project=projet1, assigned_to=etu1,
        deadline=now - timedelta(days=1), status='todo'
    )
    Task.objects.create(
        title='Integration authentification',
        description='Integrer le systeme de connexion avec JWT',
        project=projet1, assigned_to=etu3,
        deadline=now + timedelta(days=7), status='todo'
    )

    # =============================
    # PROJET 2: Site Web Institutionnel
    # =============================
    projet2 = Project.objects.create(
        name='Site Web Institutionnel',
        description='Refonte complete du site web officiel de l\'ecole avec un design moderne et responsive.',
        creator=prof1
    )
    projet2.members.add(etu1, etu3, etu4)
    print("[OK] Projet cree: Site Web Institutionnel")

    Task.objects.create(
        title='Charte graphique',
        description='Definir les couleurs et typographies du site',
        project=projet2, assigned_to=etu3,
        deadline=now - timedelta(days=3),
        status='done', completed_at=now - timedelta(days=4),
        date_fin_reelle=now - timedelta(days=4)
    )
    Task.objects.create(
        title='Page d\'accueil',
        description='Integrer la maquette de la page d\'accueil responsive',
        project=projet2, assigned_to=etu1,
        deadline=now + timedelta(days=4), status='in_progress'
    )
    Task.objects.create(
        title='Formulaire de contact',
        description='Creer le formulaire de contact avec validation cote client et serveur',
        project=projet2, assigned_to=etu4,
        deadline=now + timedelta(days=6), status='todo'
    )
    Task.objects.create(
        title='Section Actualites',
        description='Developper la section des actualites avec pagination',
        project=projet2, assigned_to=etu3,
        deadline=now + timedelta(days=8), status='todo'
    )

    # =============================
    # PROJET 3: Systeme de Gestion Bibliotheque
    # =============================
    projet3 = Project.objects.create(
        name='Systeme de Gestion Bibliotheque',
        description='Application de gestion des emprunts de la bibliotheque universitaire.',
        creator=etu1
    )
    projet3.members.add(etu2, etu3, etu5)
    print("[OK] Projet cree: Systeme de Gestion Bibliotheque")

    Task.objects.create(
        title='Modele de donnees',
        description='Concevoir le schema de la base de donnees avec Django ORM',
        project=projet3, assigned_to=etu2,
        deadline=now - timedelta(days=2),
        status='done', completed_at=now - timedelta(days=3),
        date_fin_reelle=now - timedelta(days=3)
    )
    Task.objects.create(
        title='Interface admin',
        description='Creer l\'interface d\'administration avec Django Admin',
        project=projet3, assigned_to=etu3,
        deadline=now + timedelta(days=5), status='in_progress'
    )
    Task.objects.create(
        title='Systeme d\'emprunt',
        description='Implementer la logique d\'emprunt et retour des livres',
        project=projet3, assigned_to=etu5,
        deadline=now + timedelta(days=8), status='todo'
    )
    Task.objects.create(
        title='Recherche de livres',
        description='Implementer la recherche avec filtres avances',
        project=projet3, assigned_to=etu2,
        deadline=now + timedelta(days=10), status='todo'
    )

    # =============================
    # PROJET 4: Plateforme E-Learning
    # =============================
    projet4 = Project.objects.create(
        name='Plateforme E-Learning',
        description='Developpement d\'une plateforme de cours en ligne pour l\'ESMT.',
        creator=prof2
    )
    projet4.members.add(etu2, etu4, etu5)
    print("[OK] Projet cree: Plateforme E-Learning")

    Task.objects.create(
        title='Architecture du systeme',
        description='Definir l\'architecture technique de la plateforme',
        project=projet4, assigned_to=prof2,
        deadline=now - timedelta(days=7),
        status='done', completed_at=now - timedelta(days=8),
        date_fin_reelle=now - timedelta(days=8)
    )
    Task.objects.create(
        title='Module video',
        description='Implementer le lecteur video avec tracking de progression',
        project=projet4, assigned_to=etu4,
        deadline=now + timedelta(days=6), status='in_progress'
    )
    Task.objects.create(
        title='Systeme de quiz',
        description='Creer le module de quiz interactifs',
        project=projet4, assigned_to=etu5,
        deadline=now + timedelta(days=9), status='todo'
    )
    Task.objects.create(
        title='Certificats PDF',
        description='Generer des certificats de completion automatiques',
        project=projet4, assigned_to=etu2,
        deadline=now + timedelta(days=12), status='todo'
    )

    # =============================
    # PROJET 5: Application de Covoiturage
    # =============================
    projet5 = Project.objects.create(
        name='Application de Covoiturage',
        description='Application mobile de covoiturage pour les etudiants et le personnel.',
        creator=etu2
    )
    projet5.members.add(etu1, etu4)
    print("[OK] Projet cree: Application de Covoiturage")

    Task.objects.create(
        title='Design des ecrans',
        description='Creer les maquettes de tous les ecrans de l\'application',
        project=projet5, assigned_to=etu4,
        deadline=now + timedelta(days=4), status='in_progress'
    )
    Task.objects.create(
        title='Geolocalisation',
        description='Integrer l\'API Google Maps pour la localisation',
        project=projet5, assigned_to=etu1,
        deadline=now + timedelta(days=7), status='todo'
    )
    Task.objects.create(
        title='Matching conducteur/passager',
        description='Algorithme de mise en relation',
        project=projet5, assigned_to=etu2,
        deadline=now + timedelta(days=10), status='todo'
    )

    # =============================
    # PROJET 6: Gestion des Stages
    # =============================
    projet6 = Project.objects.create(
        name='Gestion des Stages',
        description='Plateforme de gestion des stages et des conventions pour les etudiants.',
        creator=prof2
    )
    projet6.members.add(etu1, etu3, etu5)
    print("[OK] Projet cree: Gestion des Stages")

    Task.objects.create(
        title='Cahier des charges',
        description='Rediger le cahier des charges fonctionnel',
        project=projet6, assigned_to=prof2,
        deadline=now - timedelta(days=10),
        status='done', completed_at=now - timedelta(days=11),
        date_fin_reelle=now - timedelta(days=11)
    )
    Task.objects.create(
        title='Base de donnees',
        description='Concevoir et implementer la base de donnees',
        project=projet6, assigned_to=etu5,
        deadline=now + timedelta(days=3), status='done',
        completed_at=now - timedelta(days=1),
        date_fin_reelle=now - timedelta(days=1)
    )
    Task.objects.create(
        title='Formulaire de convention',
        description='Creer le formulaire de generation de convention',
        project=projet6, assigned_to=etu3,
        deadline=now + timedelta(days=6), status='in_progress'
    )
    Task.objects.create(
        title='Export PDF',
        description='Generer les conventions au format PDF',
        project=projet6, assigned_to=etu1,
        deadline=now + timedelta(days=9), status='todo'
    )

    # =============================
    # PROJET 7: Chatbot FAQ
    # =============================
    projet7 = Project.objects.create(
        name='Chatbot FAQ ESMT',
        description='Chatbot intelligent pour repondre aux questions frequentes des etudiants.',
        creator=prof1
    )
    projet7.members.add(etu2, etu5)
    print("[OK] Projet cree: Chatbot FAQ ESMT")

    Task.objects.create(
        title='Base de connaissances',
        description='Collecter et structurer les FAQ existantes',
        project=projet7, assigned_to=etu5,
        deadline=now + timedelta(days=5), status='in_progress'
    )
    Task.objects.create(
        title='Integration NLP',
        description='Integrer un moteur de traitement du langage naturel',
        project=projet7, assigned_to=etu2,
        deadline=now + timedelta(days=10), status='todo'
    )
    Task.objects.create(
        title='Interface web',
        description='Creer l\'interface de chat web',
        project=projet7, assigned_to=etu5,
        deadline=now + timedelta(days=12), status='todo'
    )

    # =============================
    # PROJET 8: Systeme de Vote Electronique
    # =============================
    projet8 = Project.objects.create(
        name='Vote Electronique',
        description='Systeme de vote electronique securise pour les elections du BDE.',
        creator=etu3
    )
    projet8.members.add(etu1, etu4)
    print("[OK] Projet cree: Vote Electronique")

    Task.objects.create(
        title='Securisation',
        description='Implementer le chiffrement et la verification des votes',
        project=projet8, assigned_to=etu3,
        deadline=now + timedelta(days=8), status='in_progress'
    )
    Task.objects.create(
        title='Interface de vote',
        description='Creer l\'interface utilisateur de vote',
        project=projet8, assigned_to=etu4,
        deadline=now + timedelta(days=6), status='todo'
    )
    Task.objects.create(
        title='Tableau des resultats',
        description='Affichage des resultats en temps reel',
        project=projet8, assigned_to=etu1,
        deadline=now + timedelta(days=10), status='todo'
    )

    # =============================
    # PROJET 9: Application de Restauration
    # =============================
    projet9 = Project.objects.create(
        name='Commande Restauration',
        description='Application de commande en ligne pour le restaurant universitaire.',
        creator=etu4
    )
    projet9.members.add(etu2, etu3)
    print("[OK] Projet cree: Commande Restauration")

    Task.objects.create(
        title='Menu du jour',
        description='Affichage dynamique du menu quotidien',
        project=projet9, assigned_to=etu4,
        deadline=now + timedelta(days=3), status='done',
        completed_at=now - timedelta(hours=12),
        date_fin_reelle=now - timedelta(hours=12)
    )
    Task.objects.create(
        title='Panier de commande',
        description='Implementer le systeme de panier',
        project=projet9, assigned_to=etu2,
        deadline=now + timedelta(days=5), status='in_progress'
    )
    Task.objects.create(
        title='Paiement mobile',
        description='Integration Wave/Orange Money',
        project=projet9, assigned_to=etu3,
        deadline=now + timedelta(days=8), status='todo'
    )

    # =============================
    # PROJET 10: Dashboard Analytics
    # =============================
    projet10 = Project.objects.create(
        name='Dashboard Analytics ESMT',
        description='Tableau de bord analytique pour le suivi des indicateurs de l\'ecole.',
        creator=prof1
    )
    projet10.members.add(etu1, etu2, etu4, etu5)
    print("[OK] Projet cree: Dashboard Analytics ESMT")

    Task.objects.create(
        title='Collecte des donnees',
        description='Definir et collecter les KPIs a suivre',
        project=projet10, assigned_to=prof1,
        deadline=now - timedelta(days=5),
        status='done', completed_at=now - timedelta(days=6),
        date_fin_reelle=now - timedelta(days=6)
    )
    Task.objects.create(
        title='Graphiques interactifs',
        description='Creer les visualisations avec Chart.js',
        project=projet10, assigned_to=etu1,
        deadline=now + timedelta(days=4), status='in_progress'
    )
    Task.objects.create(
        title='Export rapports',
        description='Generer des rapports PDF et Excel',
        project=projet10, assigned_to=etu4,
        deadline=now + timedelta(days=7), status='todo'
    )
    Task.objects.create(
        title='Alertes automatiques',
        description='Systeme de notifications pour les seuils critiques',
        project=projet10, assigned_to=etu5,
        deadline=now + timedelta(days=10), status='todo'
    )
    Task.objects.create(
        title='API de donnees',
        description='Creer l\'API REST pour l\'acces aux donnees',
        project=projet10, assigned_to=etu2,
        deadline=now + timedelta(days=6), status='todo'
    )

    # =============================
    # PROJETS SUPPLEMENTAIRES POUR PROF_DIOP
    # =============================

    # PROJET 11: Systeme IoT Campus
    projet11 = Project.objects.create(
        name='Systeme IoT Campus',
        description='Deploiement de capteurs IoT pour surveiller la consommation energetique du campus.',
        creator=prof1
    )
    projet11.members.add(etu1, etu2, etu3, etu4)
    print("[OK] Projet cree: Systeme IoT Campus")

    Task.objects.create(
        title='Installation capteurs',
        description='Installer les capteurs dans les batiments principaux',
        project=projet11, assigned_to=etu1,
        deadline=now + timedelta(days=2), status='in_progress'
    )
    Task.objects.create(
        title='Dashboard temps reel',
        description='Creer le tableau de bord de monitoring en temps reel',
        project=projet11, assigned_to=etu2,
        deadline=now + timedelta(days=5), status='todo'
    )
    Task.objects.create(
        title='Alertes consommation',
        description='Configurer les alertes en cas de surconsommation',
        project=projet11, assigned_to=etu3,
        deadline=now + timedelta(hours=12), status='todo'
    )

    # PROJET 12: Application Alumni
    projet12 = Project.objects.create(
        name='Reseau Alumni ESMT',
        description='Plateforme de networking pour les anciens etudiants de l\'ESMT.',
        creator=prof1
    )
    projet12.members.add(etu2, etu4, etu5)
    print("[OK] Projet cree: Reseau Alumni ESMT")

    Task.objects.create(
        title='Profils utilisateurs',
        description='Developper les pages de profils des alumni',
        project=projet12, assigned_to=etu2,
        deadline=now - timedelta(days=2), status='done',
        completed_at=now - timedelta(days=3),
        date_fin_reelle=now - timedelta(days=3)
    )
    Task.objects.create(
        title='Messagerie interne',
        description='Implementer le systeme de messagerie entre alumni',
        project=projet12, assigned_to=etu4,
        deadline=now + timedelta(days=4), status='in_progress'
    )
    Task.objects.create(
        title='Annuaire entreprises',
        description='Creer l\'annuaire des entreprises partenaires',
        project=projet12, assigned_to=etu5,
        deadline=now + timedelta(days=8), status='todo'
    )

    # PROJET 13: Systeme de Reservation Salles
    projet13 = Project.objects.create(
        name='Reservation Salles ESMT',
        description='Application de reservation des salles de cours et amphitheatres.',
        creator=prof1
    )
    projet13.members.add(etu1, etu3)
    print("[OK] Projet cree: Reservation Salles ESMT")

    Task.objects.create(
        title='Calendrier interactif',
        description='Developper le calendrier de reservation avec vue semaine/mois',
        project=projet13, assigned_to=etu1,
        deadline=now + timedelta(hours=6), status='in_progress'
    )
    Task.objects.create(
        title='Gestion conflits',
        description='Gerer les conflits de reservation',
        project=projet13, assigned_to=etu3,
        deadline=now + timedelta(days=3), status='todo'
    )
    Task.objects.create(
        title='Notifications email',
        description='Envoyer des confirmations par email',
        project=projet13, assigned_to=prof1,
        deadline=now + timedelta(days=1), status='todo'
    )

    # PROJET 14: Hackathon ESMT 2024
    projet14 = Project.objects.create(
        name='Hackathon ESMT 2024',
        description='Organisation du hackathon annuel de l\'ESMT avec 200 participants.',
        creator=prof1
    )
    projet14.members.add(etu1, etu2, etu3, etu4, etu5)
    print("[OK] Projet cree: Hackathon ESMT 2024")

    Task.objects.create(
        title='Site web evenement',
        description='Creer le site web de l\'evenement avec inscriptions',
        project=projet14, assigned_to=etu1,
        deadline=now - timedelta(days=1), status='done',
        completed_at=now - timedelta(days=2),
        date_fin_reelle=now - timedelta(days=2)
    )
    Task.objects.create(
        title='Plateforme de soumission',
        description='Developper la plateforme de soumission des projets',
        project=projet14, assigned_to=etu2,
        deadline=now + timedelta(hours=3), status='in_progress'
    )
    Task.objects.create(
        title='Systeme de notation',
        description='Creer le systeme de notation par le jury',
        project=projet14, assigned_to=etu3,
        deadline=now + timedelta(days=2), status='todo'
    )
    Task.objects.create(
        title='Streaming live',
        description='Configurer le streaming des presentations finales',
        project=projet14, assigned_to=etu4,
        deadline=now + timedelta(days=5), status='todo'
    )

    # PROJET 15: Intelligence Artificielle
    projet15 = Project.objects.create(
        name='IA Prediction Resultats',
        description='Modele de machine learning pour predire les resultats des etudiants.',
        creator=prof1
    )
    projet15.members.add(etu2, etu5)
    print("[OK] Projet cree: IA Prediction Resultats")

    Task.objects.create(
        title='Collecte donnees historiques',
        description='Rassembler les donnees des 5 dernieres annees',
        project=projet15, assigned_to=prof1,
        deadline=now - timedelta(days=3),
        status='done', completed_at=now - timedelta(days=4),
        date_fin_reelle=now - timedelta(days=4)
    )
    Task.objects.create(
        title='Entrainement modele',
        description='Entrainer le modele de prediction avec TensorFlow',
        project=projet15, assigned_to=etu2,
        deadline=now + timedelta(days=7), status='in_progress'
    )
    Task.objects.create(
        title='Interface predictions',
        description='Creer l\'interface pour afficher les predictions',
        project=projet15, assigned_to=etu5,
        deadline=now + timedelta(days=10), status='todo'
    )

    # PROJET 16: Securite Reseau
    projet16 = Project.objects.create(
        name='Audit Securite Reseau',
        description='Audit complet de la securite du reseau informatique de l\'ESMT.',
        creator=prof1
    )
    projet16.members.add(etu3, etu4)
    print("[OK] Projet cree: Audit Securite Reseau")

    Task.objects.create(
        title='Scan vulnerabilites',
        description='Scanner les vulnerabilites avec Nessus',
        project=projet16, assigned_to=etu3,
        deadline=now + timedelta(hours=18), status='in_progress'
    )
    Task.objects.create(
        title='Rapport audit',
        description='Rediger le rapport d\'audit de securite',
        project=projet16, assigned_to=etu4,
        deadline=now + timedelta(days=4), status='todo'
    )
    Task.objects.create(
        title='Plan remediation',
        description='Proposer un plan de remediation des failles',
        project=projet16, assigned_to=prof1,
        deadline=now + timedelta(days=6), status='todo'
    )

    print("-" * 50)

    # =============================
    # CHAT ROOMS ET MESSAGES
    # =============================
    print("[OK] Creation des salles de chat...")

    # Creer une ChatRoom pour chaque projet
    chat1 = ChatRoom.objects.create(
        name='Application Mobile ESMT - Chat',
        project=projet1
    )
    chat1.participants.add(prof1, etu1, etu2, etu3)

    chat2 = ChatRoom.objects.create(
        name='Site Web Institutionnel - Chat',
        project=projet2
    )
    chat2.participants.add(prof1, etu1, etu3, etu4)

    chat3 = ChatRoom.objects.create(
        name='Bibliotheque - Chat',
        project=projet3
    )
    chat3.participants.add(etu1, etu2, etu3, etu5)

    chat4 = ChatRoom.objects.create(
        name='E-Learning - Chat',
        project=projet4
    )
    chat4.participants.add(prof2, etu2, etu4, etu5)

    chat5 = ChatRoom.objects.create(
        name='Covoiturage - Chat',
        project=projet5
    )
    chat5.participants.add(etu2, etu1, etu4)

    chat6 = ChatRoom.objects.create(
        name='Gestion Stages - Chat',
        project=projet6
    )
    chat6.participants.add(prof2, etu1, etu3, etu5)

    # Ajouter des messages dans les chat rooms
    Message.objects.create(
        room=chat1,
        sender=prof1,
        content='Bonjour a tous! Bienvenue sur le chat du projet Application Mobile ESMT. N\'hesitez pas a poser vos questions ici.',
        created_at=now - timedelta(days=3)
    )
    Message.objects.create(
        room=chat1,
        sender=etu1,
        content='Merci prof! J\'ai une question sur les maquettes UI/UX. Quand faut-il commencer?',
        created_at=now - timedelta(days=3, hours=1)
    )
    Message.objects.create(
        room=chat1,
        sender=prof1,
        content='Moussa, la deadline est tres bientot! Les maquettes doivent etre pretes dans 3 jours.',
        created_at=now - timedelta(days=3, hours=2)
    )
    Message.objects.create(
        room=chat1,
        sender=etu2,
        content='J\'ai commande les ressources necessaires. Elles seront livrees demain.',
        created_at=now - timedelta(days=2, hours=5)
    )
    Message.objects.create(
        room=chat1,
        sender=etu3,
        content='Bonne nouvelle! J\'ai fini mon analyse des requirements.',
        created_at=now - timedelta(days=1, hours=3)
    )

    Message.objects.create(
        room=chat2,
        sender=prof1,
        content='Equipe Site Web! Nous allons refondre completement le site institutionnel.',
        created_at=now - timedelta(days=4, hours=8)
    )
    Message.objects.create(
        room=chat2,
        sender=etu3,
        content='J\'ai termine la charte graphique! Vous pouvez la consulter dans les fichiers partages.',
        created_at=now - timedelta(days=4, hours=7)
    )
    Message.objects.create(
        room=chat2,
        sender=etu1,
        content='Excellent travail Ibrahima! Je commence a integrer la page d\'accueil maintenant.',
        created_at=now - timedelta(days=4, hours=6)
    )
    Message.objects.create(
        room=chat2,
        sender=etu4,
        content='Quelqu\'un peut me recommander un bon tool pour les formulaires?',
        created_at=now - timedelta(days=2, hours=2)
    )

    Message.objects.create(
        room=chat3,
        sender=etu2,
        content='Salut! J\'ai commence la conception de la base de donnees pour la bibliotheque.',
        created_at=now - timedelta(days=3, hours=4)
    )
    Message.objects.create(
        room=chat3,
        sender=etu3,
        content='Super! Peux-tu me partager le schema? Je dois faire l\'interface admin.',
        created_at=now - timedelta(days=3, hours=3)
    )
    Message.objects.create(
        room=chat3,
        sender=etu2,
        content='Je vais t\'envoyer ca ce soir sur email. C\'est presque pret!',
        created_at=now - timedelta(days=3, hours=2)
    )

    Message.objects.create(
        room=chat4,
        sender=prof2,
        content='Bienvenue sur le projet Plateforme E-Learning! Voici les objectifs principaux...',
        created_at=now - timedelta(days=5)
    )
    Message.objects.create(
        room=chat4,
        sender=etu4,
        content='Prof, le lecteur video est-il compatible avec tous les formats?',
        created_at=now - timedelta(days=4, hours=6)
    )
    Message.objects.create(
        room=chat4,
        sender=prof2,
        content='Oui, nous supportons MP4, WebM et OGG. Utilise ffmpeg pour les conversions.',
        created_at=now - timedelta(days=4, hours=5)
    )

    Message.objects.create(
        room=chat5,
        sender=etu2,
        content='Equipe covoiturage! J\'ai contacte Google pour les cles API Maps.',
        created_at=now - timedelta(days=2, hours=10)
    )
    Message.objects.create(
        room=chat5,
        sender=etu1,
        content='Parfait! Je suis pret a commencer l\'integration de la geolocalisation.',
        created_at=now - timedelta(days=2, hours=9)
    )

    print(f"[OK] {ChatRoom.objects.count()} salles de chat creees")
    print(f"[OK] {Message.objects.count()} messages crees")

    # =============================
    # DIRECT MESSAGES
    # =============================
    print("[OK] Creation des messages directs...")

    DirectMessage.objects.create(
        sender=prof1,
        receiver=etu1,
        content='Moussa, comment avancent tes taches? As-tu besoin d\'aide?',
        created_at=now - timedelta(hours=5)
    )
    DirectMessage.objects.create(
        sender=etu1,
        receiver=prof1,
        content='Tout va bien prof! J\'ai presque fini. Je vais soumettre demain.',
        created_at=now - timedelta(hours=4)
    )
    DirectMessage.objects.create(
        sender=prof1,
        receiver=etu2,
        content='Fatou, tu es assignee a plusieurs taches critiques. Peux-tu me faire un point?',
        created_at=now - timedelta(hours=8)
    )
    DirectMessage.objects.create(
        sender=prof1,
        receiver=etu3,
        content='Ibrahima, ton travail sur la charte graphique etait excellent!',
        created_at=now - timedelta(hours=12)
    )
    DirectMessage.objects.create(
        sender=etu3,
        receiver=prof1,
        content='Merci beaucoup prof! J\'ai vraiment apprecie ce projet.',
        created_at=now - timedelta(hours=11)
    )
    DirectMessage.objects.create(
        sender=etu1,
        receiver=etu2,
        content='Fatou, peux-tu m\'envoyer le dernier fichier du design?',
        created_at=now - timedelta(hours=3)
    )
    DirectMessage.objects.create(
        sender=etu2,
        receiver=etu1,
        content='Bien sur! Je vais te l\'envoyer par email tout de suite.',
        created_at=now - timedelta(hours=2)
    )

    print(f"[OK] {DirectMessage.objects.count()} messages directs crees")

    # =============================
    # CALENDAR EVENTS
    # =============================
    print("[OK] Creation des evenements calendrier...")

    # Creer des evenements calendrier pour les taches
    CalendarEvent.objects.create(
        title='Deadline: Maquettes UI/UX',
        description='Les maquettes de l\'application mobile doivent etre terminees',
        event_type='task_deadline',
        start_datetime=now - timedelta(days=5),
        end_datetime=now - timedelta(days=5),
        all_day=True,
        user=etu1,
        task=Task.objects.filter(title='Maquettes UI/UX').first(),
        project=projet1,
        color='#FF6B6B'
    )

    CalendarEvent.objects.create(
        title='Deadline: Configuration React Native',
        description='Configuration de l\'environnement React Native pour le projet',
        event_type='task_deadline',
        start_datetime=now + timedelta(days=3),
        end_datetime=now + timedelta(days=3),
        all_day=True,
        user=etu2,
        task=Task.objects.filter(title='Configuration React Native').first(),
        project=projet1,
        color='#4ECDC4'
    )

    CalendarEvent.objects.create(
        title='Deadline: Charte graphique',
        description='Finaliser la charte graphique du site web',
        event_type='task_deadline',
        start_datetime=now - timedelta(days=3),
        end_datetime=now - timedelta(days=3),
        all_day=True,
        user=etu3,
        task=Task.objects.filter(title='Charte graphique').first(),
        project=projet2,
        color='#95E1D3'
    )

    CalendarEvent.objects.create(
        title='Deadline: Page d\'accueil',
        description='Integrer la page d\'accueil du site',
        event_type='task_deadline',
        start_datetime=now + timedelta(days=4),
        end_datetime=now + timedelta(days=4),
        all_day=True,
        user=etu1,
        task=Task.objects.filter(title='Page d\'accueil').first(),
        project=projet2,
        color='#FFFACD'
    )

    CalendarEvent.objects.create(
        title='Deadline: Modele de donnees',
        description='Concevoir la base de donnees pour la bibliotheque',
        event_type='task_deadline',
        start_datetime=now - timedelta(days=2),
        end_datetime=now - timedelta(days=2),
        all_day=True,
        user=etu2,
        task=Task.objects.filter(title='Modele de donnees').first(),
        project=projet3,
        color='#FFB6C1'
    )

    CalendarEvent.objects.create(
        title='Deadline: Interface admin',
        description='Creer l\'interface d\'administration Django Admin',
        event_type='task_deadline',
        start_datetime=now + timedelta(days=5),
        end_datetime=now + timedelta(days=5),
        all_day=True,
        user=etu3,
        task=Task.objects.filter(title='Interface admin').first(),
        project=projet3,
        color='#87CEEB'
    )

    CalendarEvent.objects.create(
        title='Deadline: Architecture du systeme',
        description='Planifier l\'architecture de la plateforme E-Learning',
        event_type='task_deadline',
        start_datetime=now - timedelta(days=7),
        end_datetime=now - timedelta(days=7),
        all_day=True,
        user=prof2,
        task=Task.objects.filter(title='Architecture du systeme').first(),
        project=projet4,
        color='#DDA0DD'
    )

    CalendarEvent.objects.create(
        title='Deadline: Module video',
        description='Implementer le lecteur video avec tracking',
        event_type='task_deadline',
        start_datetime=now + timedelta(days=6),
        end_datetime=now + timedelta(days=6),
        all_day=True,
        user=etu4,
        task=Task.objects.filter(title='Module video').first(),
        project=projet4,
        color='#FFD700'
    )

    # Ajouter des evenements de reunion
    CalendarEvent.objects.create(
        title='Reunion d\'equipe - Projet Mobile',
        description='Reunion de synchronisation avec l\'equipe de developpement',
        event_type='meeting',
        start_datetime=now + timedelta(days=1, hours=10),
        end_datetime=now + timedelta(days=1, hours=11),
        user=prof1,
        project=projet1,
        color='#32CD32'
    )

    CalendarEvent.objects.create(
        title='Reunion de suivi - Site Web',
        description='Point d\'avancement sur le refonte du site',
        event_type='meeting',
        start_datetime=now + timedelta(days=2, hours=14),
        end_datetime=now + timedelta(days=2, hours=15),
        user=prof1,
        project=projet2,
        color='#FF8C00'
    )

    CalendarEvent.objects.create(
        title='Reunion - Plateforme E-Learning',
        description='Discussion sur les specifications techniques',
        event_type='meeting',
        start_datetime=now + timedelta(days=3, hours=9),
        end_datetime=now + timedelta(days=3, hours=10),
        user=prof2,
        project=projet4,
        color='#20B2AA'
    )

    CalendarEvent.objects.create(
        title='Reunion - Hackathon ESMT',
        description='Preparation des derniers details de l\'evenement',
        event_type='meeting',
        start_datetime=now + timedelta(hours=4),
        end_datetime=now + timedelta(hours=5),
        user=prof1,
        project=projet14,
        color='#FF69B4'
    )

    # Ajouter des jalons de projet
    CalendarEvent.objects.create(
        title='Jalon: Beta release - Application Mobile',
        description='Premiere version beta disponible pour les tests',
        event_type='project_milestone',
        start_datetime=now + timedelta(days=10),
        all_day=True,
        user=prof1,
        project=projet1,
        color='#00CED1'
    )

    CalendarEvent.objects.create(
        title='Jalon: Lancement - Site Web',
        description='Mise en ligne du nouveau site institutionnel',
        event_type='project_milestone',
        start_datetime=now + timedelta(days=15),
        all_day=True,
        user=prof1,
        project=projet2,
        color='#DC143C'
    )

    CalendarEvent.objects.create(
        title='Jalon: Plateforme operational',
        description='La plateforme E-Learning est prete pour les cours',
        event_type='project_milestone',
        start_datetime=now + timedelta(days=20),
        all_day=True,
        user=prof2,
        project=projet4,
        color='#228B22'
    )

    # Ajouter des rappels
    CalendarEvent.objects.create(
        title='Rappel: Deadline proche - Tests unitaires',
        description='N\'oublie pas de terminer tes tests!',
        event_type='reminder',
        start_datetime=now - timedelta(hours=1),
        end_datetime=now,
        user=etu1,
        task=Task.objects.filter(title='Tests unitaires').first(),
        color='#FFD700'
    )

    CalendarEvent.objects.create(
        title='Rappel: Reunion importante demain',
        description='Reunion de synchronisation a 10h demain matin',
        event_type='reminder',
        start_datetime=now + timedelta(days=1, hours=9),
        user=prof1,
        color='#FF6347'
    )

    print(f"[OK] {CalendarEvent.objects.count()} evenements calendrier crees")

    print("-" * 50)

    # Compter les taches
    total_tasks = Task.objects.count()
    done_tasks = Task.objects.filter(status='done').count()
    in_progress_tasks = Task.objects.filter(status='in_progress').count()
    todo_tasks = Task.objects.filter(status='todo').count()
    overdue_tasks = Task.objects.filter(status__in=['todo', 'in_progress'], deadline__lt=now).count()

    print(f"[OK] {total_tasks} taches creees")
    print(f"     - Terminees: {done_tasks}")
    print(f"     - En cours: {in_progress_tasks}")
    print(f"     - A faire: {todo_tasks}")
    print(f"     - En retard: {overdue_tasks}")

    # =============================
    # NOTIFICATIONS
    # =============================

    # Notifications de taches terminees
    Notification.objects.create(
        user=prof1,
        notification_type='completion',
        title='Tache terminee',
        message='La tache "Maquettes UI/UX" a ete terminee par Moussa Ndiaye dans le projet Application Mobile ESMT',
        is_read=False,
        created_at=now - timedelta(hours=1)
    )
    Notification.objects.create(
        user=prof1,
        notification_type='completion',
        title='Tache terminee',
        message='La tache "Profils utilisateurs" a ete terminee par Fatou Fall dans le projet Reseau Alumni',
        is_read=False,
        created_at=now - timedelta(hours=2)
    )
    Notification.objects.create(
        user=prof1,
        notification_type='completion',
        title='Tache terminee',
        message='La tache "Site web evenement" a ete terminee par Moussa Ndiaye pour le Hackathon',
        is_read=False,
        created_at=now - timedelta(hours=5)
    )

    # Notifications de deadlines proches
    Notification.objects.create(
        user=prof1,
        notification_type='deadline',
        title='Deadline dans 6 heures!',
        message='La tache "Calendrier interactif" du projet Reservation Salles arrive a echeance dans 6 heures!',
        is_read=False,
        created_at=now - timedelta(minutes=30)
    )
    Notification.objects.create(
        user=prof1,
        notification_type='deadline',
        title='Deadline dans 3 heures!',
        message='La tache "Plateforme de soumission" du Hackathon ESMT 2024 doit etre terminee dans 3 heures!',
        is_read=False,
        created_at=now - timedelta(minutes=15)
    )
    Notification.objects.create(
        user=prof1,
        notification_type='deadline',
        title='Deadline demain',
        message='La tache "Notifications email" du projet Reservation Salles est due demain.',
        is_read=False,
        created_at=now - timedelta(hours=3)
    )
    Notification.objects.create(
        user=prof1,
        notification_type='deadline',
        title='Deadline proche',
        message='La tache "Alertes consommation" du projet IoT Campus arrive a echeance dans 12 heures.',
        is_read=False,
        created_at=now - timedelta(hours=1)
    )

    # Notifications de rappels
    Notification.objects.create(
        user=prof1,
        notification_type='reminder',
        title='Rappel: 5 taches en attente',
        message='Vous avez 5 taches en attente dans vos projets. N\'oubliez pas de les traiter.',
        is_read=False,
        created_at=now - timedelta(hours=4)
    )
    Notification.objects.create(
        user=prof1,
        notification_type='reminder',
        title='Rappel projet Hackathon',
        message='Le Hackathon ESMT 2024 approche! 3 taches sont encore en cours.',
        is_read=False,
        created_at=now - timedelta(hours=6)
    )
    Notification.objects.create(
        user=prof1,
        notification_type='reminder',
        title='Rappel hebdomadaire',
        message='Resume de la semaine: 4 taches terminees, 8 en cours, 12 a faire.',
        is_read=True,
        created_at=now - timedelta(days=1)
    )

    # Notifications d'assignations
    Notification.objects.create(
        user=prof1,
        notification_type='assignment',
        title='Nouvelle tache assignee',
        message='Vous avez ete assigne a la tache "Plan remediation" dans le projet Audit Securite Reseau.',
        is_read=False,
        created_at=now - timedelta(hours=2)
    )
    Notification.objects.create(
        user=prof1,
        notification_type='assignment',
        title='Nouvelle tache assignee',
        message='Vous avez ete assigne a la tache "Notifications email" dans le projet Reservation Salles.',
        is_read=False,
        created_at=now - timedelta(hours=8)
    )

    # Notifications de retard
    Notification.objects.create(
        user=prof1,
        notification_type='deadline',
        title='Tache en retard!',
        message='La tache "Tests unitaires" du projet Application Mobile ESMT est en retard de 1 jour!',
        is_read=False,
        created_at=now - timedelta(hours=12)
    )
    Notification.objects.create(
        user=prof1,
        notification_type='deadline',
        title='Attention: Retard detecte',
        message='Plusieurs taches de vos projets sont en retard. Veuillez verifier le tableau de bord.',
        is_read=False,
        created_at=now - timedelta(hours=10)
    )

    # Notifications diverses
    Notification.objects.create(
        user=prof1,
        notification_type='completion',
        title='Projet presque termine!',
        message='Le projet "Dashboard Analytics ESMT" est complete a 80%. Plus que quelques taches!',
        is_read=True,
        created_at=now - timedelta(days=2)
    )
    Notification.objects.create(
        user=prof1,
        notification_type='reminder',
        title='Nouveau membre',
        message='Aissatou Diallo a rejoint le projet Hackathon ESMT 2024.',
        is_read=True,
        created_at=now - timedelta(days=3)
    )
    Notification.objects.create(
        user=prof1,
        notification_type='reminder',
        title='Performance mensuelle',
        message='Felicitations! Vous avez termine 92% de vos taches dans les delais ce mois-ci.',
        is_read=True,
        created_at=now - timedelta(days=5)
    )
    Notification.objects.create(
        user=prof1,
        notification_type='assignment',
        title='Projet urgent',
        message='Le projet "Audit Securite Reseau" necessite votre attention immediate.',
        is_read=False,
        created_at=now - timedelta(minutes=45)
    )

    print("[OK] 18 notifications creees pour prof_diop")

    # =============================
    # NOTIFICATIONS POUR LES AUTRES UTILISATEURS
    # =============================

    # Creer notifications pour les etudiants
    Notification.objects.create(
        user=etu1,
        notification_type='assignment',
        title='Nouvelle tache assignee',
        message='La tache "Tests unitaires" vous a ete assignee dans le projet Application Mobile ESMT',
        is_read=False
    )
    Notification.objects.create(
        user=etu1,
        notification_type='deadline',
        title='Tache en retard',
        message='La tache "Tests unitaires" a depasse sa date limite. Veuillez la terminer rapidement.',
        is_read=False
    )
    Notification.objects.create(
        user=etu1,
        notification_type='reminder',
        title='Rappel',
        message='Vous avez 3 taches en attente cette semaine.',
        is_read=False
    )
    Notification.objects.create(
        user=etu2,
        notification_type='reminder',
        title='Rappel de deadline',
        message='La tache "Configuration React Native" arrive a echeance dans 3 jours',
        is_read=False
    )
    Notification.objects.create(
        user=etu2,
        notification_type='assignment',
        title='Nouvelle assignation',
        message='Vous avez ete assigne a la tache "Entrainement modele" du projet IA.',
        is_read=False
    )
    Notification.objects.create(
        user=etu3,
        notification_type='assignment',
        title='Nouvelle tache',
        message='Vous avez ete assigne a la tache "Formulaire de convention"',
        is_read=False
    )
    Notification.objects.create(
        user=etu3,
        notification_type='deadline',
        title='Deadline proche',
        message='La tache "Scan vulnerabilites" arrive a echeance dans 18 heures.',
        is_read=False
    )
    Notification.objects.create(
        user=prof2,
        notification_type='reminder',
        title='Rappel projet',
        message='Le projet "Plateforme E-Learning" a 2 taches en attente',
        is_read=False
    )
    Notification.objects.create(
        user=prof2,
        notification_type='completion',
        title='Tache terminee',
        message='La tache "Base de donnees" a ete terminee par Oumar Sy.',
        is_read=False
    )
    Notification.objects.create(
        user=etu4,
        notification_type='deadline',
        title='Deadline proche',
        message='La tache "Design des ecrans" arrive a echeance dans 4 jours',
        is_read=False
    )
    Notification.objects.create(
        user=etu5,
        notification_type='assignment',
        title='Nouvelle assignation',
        message='Vous avez ete assigne a 3 nouvelles taches cette semaine',
        is_read=False
    )

    total_notifications = Notification.objects.count()
    prof1_notifications = Notification.objects.filter(user=prof1).count()
    print(f"[OK] {total_notifications} notifications creees au total")
    print(f"     - Pour prof_diop: {prof1_notifications}")

    print("")
    print("=" * 50)
    print("DONNEES DE TEST CREEES AVEC SUCCES")
    print("=" * 50)
    print("")
    print("COMPTES DE CONNEXION:")
    print("  Admin:        admin / admin123")
    print("  Professeur 1: prof_diop / Test123!  ")
    print("  Professeur 2: prof_sow / Test123!")
    print("  Etudiant 1:   etudiant_ndiaye / Test123!")
    print("  Etudiant 2:   etudiant_fall / Test123!")
    print("  Etudiant 3:   etudiant_ba / Test123!")
    print("  Etudiant 4:   etudiant_diallo / Test123!")
    print("  Etudiant 5:   etudiant_sy / Test123!")
    print("")
    total_projects = Project.objects.count()
    prof1_projects = Project.objects.filter(creator=prof1).count()
    print(f"PROJETS: {total_projects} (dont {prof1_projects} pour prof_diop)")
    print(f"TACHES: {total_tasks}")
    print(f"NOTIFICATIONS: {total_notifications} (dont {prof1_notifications} pour prof_diop)")

    # Statistiques chat
    total_chatrooms = ChatRoom.objects.count()
    total_messages = Message.objects.count()
    total_direct_messages = DirectMessage.objects.count()
    print(f"CHATS:")
    print(f"  - Salles de chat: {total_chatrooms}")
    print(f"  - Messages: {total_messages}")
    print(f"  - Messages directs: {total_direct_messages}")

    # Statistiques calendrier
    total_events = CalendarEvent.objects.count()
    events_by_type = {}
    for event in CalendarEvent.objects.values('event_type').distinct():
        count = CalendarEvent.objects.filter(event_type=event['event_type']).count()
        events_by_type[event['event_type']] = count
    print(f"CALENDRIER:")
    print(f"  - Total evenements: {total_events}")
    for event_type, count in events_by_type.items():
        print(f"    - {event_type}: {count}")
    print("")


if __name__ == '__main__':
    create_test_data()
