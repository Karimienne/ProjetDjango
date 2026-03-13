"""
Fichier de fixtures pytest pour les tests du projet Django.
"""
import pytest
from django.contrib.auth import get_user_model
from rest_framework.test import APIClient
from datetime import timedelta
from django.utils import timezone

User = get_user_model()


@pytest.fixture
def api_client():
    """Client API non authentifié"""
    return APIClient()


@pytest.fixture
def student_user(db):
    """Crée un utilisateur étudiant"""
    user = User.objects.create_user(
        username='student_test',
        email='student@esmt.sn',
        password='testpass123',
        role='student',
        first_name='Etudiant',
        last_name='Test'
    )
    return user


@pytest.fixture
def professor_user(db):
    """Crée un utilisateur professeur"""
    user = User.objects.create_user(
        username='professor_test',
        email='professor@esmt.sn',
        password='testpass123',
        role='professor',
        first_name='Professeur',
        last_name='Test'
    )
    return user


@pytest.fixture
def authenticated_client(student_user):
    """Client API authentifié avec un étudiant"""
    client = APIClient()
    client.force_authenticate(user=student_user)
    return client


@pytest.fixture
def professor_authenticated_client(professor_user):
    """Client API authentifié avec un professeur"""
    client = APIClient()
    client.force_authenticate(user=professor_user)
    return client


@pytest.fixture
def project(db, professor_user):
    """Crée un projet de test"""
    from projects.models import Project

    project = Project.objects.create(
        name='Projet Test',
        description='Description du projet test',
        creator=professor_user
    )
    return project


@pytest.fixture
def project_with_members(project, student_user):
    """Projet avec un membre étudiant"""
    project.members.add(student_user)
    return project


@pytest.fixture
def project_with_student(project, student_user):
    """Alias pour project_with_members - Projet avec un membre étudiant"""
    project.members.add(student_user)
    return project


@pytest.fixture
def student_client(student_user):
    """Client API authentifié avec un étudiant"""
    client = APIClient()
    client.force_authenticate(user=student_user)
    return client


@pytest.fixture
def task(db, project, student_user):
    """Crée une tâche de test"""
    from tasks.models import Task

    # Ajouter l'étudiant comme membre du projet pour qu'il puisse voir la tâche
    project.members.add(student_user)

    task = Task.objects.create(
        title='Tâche Test',
        description='Description de la tâche test',
        project=project,
        assigned_to=student_user,
        status='todo',
        deadline=timezone.now() + timedelta(days=7)
    )
    return task


@pytest.fixture
def completed_task(db, project, professor_user):
    """Crée une tâche complétée"""
    from tasks.models import Task

    task = Task.objects.create(
        title='Tâche Complétée',
        description='Description de la tâche complétée',
        project=project,
        assigned_to=professor_user,
        status='done',
        deadline=timezone.now() + timedelta(days=7),
        completed_at=timezone.now(),
        date_fin_reelle=timezone.now()
    )
    return task


@pytest.fixture
def overdue_task(db, project, student_user):
    """Crée une tâche en retard"""
    from tasks.models import Task

    # Ajouter l'étudiant comme membre du projet
    project.members.add(student_user)

    task = Task.objects.create(
        title='Tâche en retard',
        description='Description de la tâche en retard',
        project=project,
        assigned_to=student_user,
        status='in_progress',
        deadline=timezone.now() - timedelta(days=3)
    )
    return task


@pytest.fixture
def notification(db, professor_user, task):
    """Crée une notification de test"""
    from notifications.models import Notification

    notification = Notification.objects.create(
        user=professor_user,
        task=task,
        notification_type='deadline_reminder',
        title='Rappel de deadline',
        message='Votre tâche arrive à échéance bientôt'
    )
    return notification

