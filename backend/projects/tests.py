import pytest
from django.contrib.auth import get_user_model
from rest_framework import status
from projects.models import Project

User = get_user_model()


@pytest.mark.django_db
class TestProjectModel:
    """Tests pour le modèle Project"""

    def test_create_project(self, professor_user):
        project = Project.objects.create(
            name='Nouveau Projet',
            description='Description',
            creator=professor_user
        )
        assert project.name == 'Nouveau Projet'
        assert project.creator == professor_user
        assert str(project) == 'Nouveau Projet'

    def test_project_members(self, project, student_user):
        project.members.add(student_user)
        assert student_user in project.members.all()


@pytest.mark.django_db
class TestProjectAPI:
    """Tests pour l'API des projets"""

    def test_list_projects_unauthenticated(self, api_client):
        """Un utilisateur non authentifié ne peut pas lister les projets"""
        response = api_client.get('/api/projects/')
        assert response.status_code == status.HTTP_401_UNAUTHORIZED

    def test_list_projects_authenticated(self, authenticated_client, project):
        """Un utilisateur authentifié peut voir ses projets"""
        response = authenticated_client.get('/api/projects/')
        assert response.status_code == status.HTTP_200_OK

    def test_create_project(self, authenticated_client):
        """Création d'un nouveau projet"""
        data = {
            'name': 'Projet API',
            'description': 'Créé via API'
        }
        response = authenticated_client.post('/api/projects/', data, format='json')
        assert response.status_code == status.HTTP_201_CREATED
        assert response.data['name'] == 'Projet API'

    def test_retrieve_project(self, authenticated_client, project_with_members):
        """Récupérer les détails d'un projet (utilisateur est membre)"""
        response = authenticated_client.get(f'/api/projects/{project_with_members.id}/')
        assert response.status_code == status.HTTP_200_OK
        assert response.data['name'] == project_with_members.name

    def test_update_project_as_creator(self, professor_authenticated_client, project):
        """Le créateur peut modifier son projet"""
        data = {'name': 'Projet Modifié'}
        response = professor_authenticated_client.patch(f'/api/projects/{project.id}/', data, format='json')
        assert response.status_code == status.HTTP_200_OK
        assert response.data['name'] == 'Projet Modifié'

    def test_update_project_as_non_creator(self, student_client, project_with_student):
        """Un membre non-créateur ne peut pas modifier le projet"""
        data = {'name': 'Tentative'}
        response = student_client.patch(f'/api/projects/{project_with_student.id}/', data)
        assert response.status_code == status.HTTP_403_FORBIDDEN

    def test_delete_project_as_creator(self, professor_authenticated_client, project):
        """Le créateur peut supprimer son projet"""
        response = professor_authenticated_client.delete(f'/api/projects/{project.id}/')
        assert response.status_code == status.HTTP_204_NO_CONTENT
        assert not Project.objects.filter(id=project.id).exists()

    def test_add_member(self, professor_authenticated_client, project, student_user):
        """Le créateur peut ajouter un membre"""
        response = professor_authenticated_client.post(
            f'/api/projects/{project.id}/add_member/',
            {'user_id': student_user.id},
            format='json'
        )
        assert response.status_code == status.HTTP_200_OK
        project.refresh_from_db()
        assert student_user in project.members.all()

    def test_remove_member(self, professor_authenticated_client, project_with_student, student_user):
        """Le créateur peut retirer un membre"""
        response = professor_authenticated_client.post(
            f'/api/projects/{project_with_student.id}/remove_member/',
            {'user_id': student_user.id},
            format='json'
        )
        assert response.status_code == status.HTTP_200_OK
        project_with_student.refresh_from_db()
        assert student_user not in project_with_student.members.all()

