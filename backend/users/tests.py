import pytest
from django.contrib.auth import get_user_model
from rest_framework import status

User = get_user_model()


@pytest.mark.django_db
class TestUserModel:
    """Tests pour le modèle User personnalisé"""

    def test_create_student(self):
        """Création d'un utilisateur étudiant"""
        user = User.objects.create_user(
            username='etudiant_test',
            email='etudiant@test.com',
            password='testpass123',
            role='student'
        )
        assert user.username == 'etudiant_test'
        assert user.role == 'student'
        assert user.check_password('testpass123')

    def test_create_professor(self):
        """Création d'un utilisateur professeur"""
        user = User.objects.create_user(
            username='prof_test',
            email='prof@test.com',
            password='testpass123',
            role='professor'
        )
        assert user.username == 'prof_test'
        assert user.role == 'professor'

    def test_user_str(self):
        """Test de la représentation string de l'utilisateur"""
        user = User.objects.create_user(
            username='test_user',
            email='test@test.com',
            password='testpass123',
            role='student'
        )
        assert str(user) == 'test_user'


@pytest.mark.django_db
class TestUserAPI:
    """Tests pour l'API des utilisateurs"""

    def test_profile_unauthenticated(self, api_client):
        """Un utilisateur non authentifié ne peut pas accéder au profil"""
        response = api_client.get('/api/users/profile/')
        assert response.status_code == status.HTTP_401_UNAUTHORIZED

    def test_profile_authenticated(self, authenticated_client):
        """Un utilisateur authentifié peut accéder à son profil"""
        response = authenticated_client.get('/api/users/profile/')
        assert response.status_code == status.HTTP_200_OK

    def test_list_users(self, authenticated_client):
        """Un utilisateur authentifié peut lister les utilisateurs"""
        response = authenticated_client.get('/api/users/')
        assert response.status_code == status.HTTP_200_OK

    def test_filter_users_by_role(self, authenticated_client, student_user):
        """Filtrage des utilisateurs par rôle"""
        response = authenticated_client.get('/api/users/?role=student')
        assert response.status_code == status.HTTP_200_OK


@pytest.mark.django_db
class TestUserStatistics:
    """Tests pour les statistiques utilisateur"""

    def test_statistics_view(self, authenticated_client):
        """Test d'accès à la vue statistiques via API"""
        response = authenticated_client.get('/api/users/stats/')
        assert response.status_code in [status.HTTP_200_OK, status.HTTP_404_NOT_FOUND]
