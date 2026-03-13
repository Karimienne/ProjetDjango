import pytest
from django.contrib.auth import get_user_model
from rest_framework import status

from notifications.models import Notification
from tasks.models import Task
from projects.models import Project

User = get_user_model()


@pytest.mark.django_db
class TestNotificationModel:
    """Tests pour le modèle Notification"""

    def test_create_notification(self, professor_user, task):
        """Création d'une notification"""
        notification = Notification.objects.create(
            user=professor_user,
            task=task,
            notification_type='deadline_reminder',
            title='Rappel de deadline',
            message='Votre tâche arrive à échéance'
        )
        assert notification.user == professor_user
        assert notification.is_read is False
        assert notification.is_email_sent is False

    def test_notification_str(self, professor_user, task):
        """Test de la représentation string"""
        notification = Notification.objects.create(
            user=professor_user,
            task=task,
            notification_type='task_assigned',
            title='Tâche assignée',
            message='Une tâche vous a été assignée'
        )
        assert 'task_assigned' in str(notification)
        assert professor_user.username in str(notification)


@pytest.mark.django_db
class TestNotificationAPI:
    """Tests pour l'API des notifications"""

    def test_list_notifications_unauthenticated(self, api_client):
        """Un utilisateur non authentifié ne peut pas lister les notifications"""
        response = api_client.get('/api/notifications/')
        assert response.status_code == status.HTTP_401_UNAUTHORIZED

    def test_list_notifications_authenticated(self, authenticated_client):
        """Un utilisateur authentifié peut voir ses notifications"""
        response = authenticated_client.get('/api/notifications/')
        assert response.status_code == status.HTTP_200_OK

    def test_unread_notifications(self, authenticated_client):
        """Récupération des notifications non lues"""
        response = authenticated_client.get('/api/notifications/unread/')
        assert response.status_code == status.HTTP_200_OK

    def test_mark_all_read(self, authenticated_client):
        """Marquer toutes les notifications comme lues"""
        response = authenticated_client.post('/api/notifications/mark_all_read/')
        assert response.status_code == status.HTTP_200_OK
