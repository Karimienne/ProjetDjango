import pytest
from django.contrib.auth import get_user_model
from django.utils import timezone
from rest_framework import status
from datetime import timedelta
from tasks.models import Task
from projects.models import Project

User = get_user_model()


@pytest.mark.django_db
class TestTaskModel:
    """Tests pour le modèle Task"""

    def test_create_task(self, project, student_user):
        task = Task.objects.create(
            title='Nouvelle tâche',
            description='Description',
            deadline=timezone.now() + timedelta(days=5),
            project=project,
            assigned_to=student_user
        )
        assert task.title == 'Nouvelle tâche'
        assert task.status == 'todo'
        assert str(task) == 'Nouvelle tâche'

    def test_task_default_status(self, project, student_user):
        """Le statut par défaut est 'todo'"""
        task = Task.objects.create(
            title='Test',
            description='Test',
            deadline=timezone.now() + timedelta(days=1),
            project=project,
            assigned_to=student_user
        )
        assert task.status == 'todo'


@pytest.mark.django_db
class TestTaskAPI:
    """Tests pour l'API des tâches"""

    def test_list_tasks_unauthenticated(self, api_client):
        """Un utilisateur non authentifié ne peut pas lister les tâches"""
        response = api_client.get('/api/tasks/')
        assert response.status_code == status.HTTP_401_UNAUTHORIZED

    def test_list_my_tasks(self, student_client, task):
        """Un utilisateur peut voir ses tâches"""
        response = student_client.get('/api/tasks/my_tasks/')
        assert response.status_code == status.HTTP_200_OK

    def test_create_task_as_project_creator(self, authenticated_client, project, student_user):
        """Le créateur du projet peut créer une tâche"""
        # Ajouter l'étudiant comme membre pour pouvoir lui assigner une tâche
        project.members.add(student_user)

        data = {
            'title': 'Nouvelle tâche',
            'description': 'Via API',
            'deadline': (timezone.now() + timedelta(days=7)).isoformat(),
            'project': project.id,
            'assigned_to': student_user.id
        }
        response = authenticated_client.post('/api/tasks/', data, format='json')
        assert response.status_code == status.HTTP_201_CREATED

    def test_student_cannot_assign_professor(self, student_client, project_with_student, professor_user):
        """Un étudiant ne peut pas assigner une tâche à un professeur"""
        data = {
            'title': 'Tâche interdite',
            'description': 'Test',
            'deadline': (timezone.now() + timedelta(days=7)).isoformat(),
            'project': project_with_student.id,
            'assigned_to': professor_user.id
        }
        response = student_client.post('/api/tasks/', data, format='json')
        # Devrait échouer car étudiant assigne prof
        assert response.status_code == status.HTTP_400_BAD_REQUEST

    def test_update_task_status(self, student_client, task):
        """L'utilisateur assigné peut mettre à jour le statut"""
        response = student_client.post(
            f'/api/tasks/{task.id}/update_status/',
            {'status': 'in_progress'},
            format='json'
        )
        assert response.status_code == status.HTTP_200_OK
        task.refresh_from_db()
        assert task.status == 'in_progress'

    def test_complete_task_sets_completed_at(self, student_client, task):
        """Compléter une tâche définit completed_at"""
        response = student_client.post(
            f'/api/tasks/{task.id}/update_status/',
            {'status': 'done'},
            format='json'
        )
        assert response.status_code == status.HTTP_200_OK
        task.refresh_from_db()
        assert task.status == 'done'
        assert task.completed_at is not None

    def test_reopen_task_clears_completed_at(self, professor_authenticated_client, completed_task):
        """Réouvrir une tâche efface completed_at"""
        # professor_authenticated_client est le professeur, qui est le créateur du projet
        # et à qui la tâche est assignée
        response = professor_authenticated_client.post(
            f'/api/tasks/{completed_task.id}/update_status/',
            {'status': 'in_progress'},
            format='json'
        )
        assert response.status_code == status.HTTP_200_OK
        completed_task.refresh_from_db()
        assert completed_task.completed_at is None

    def test_overdue_tasks(self, student_client, overdue_task):
        """Liste des tâches en retard"""
        response = student_client.get('/api/tasks/overdue/')
        assert response.status_code == status.HTTP_200_OK

    def test_delete_task_as_creator(self, authenticated_client, task):
        """Le créateur du projet peut supprimer une tâche"""
        response = authenticated_client.delete(f'/api/tasks/{task.id}/')
        assert response.status_code == status.HTTP_204_NO_CONTENT


@pytest.mark.django_db
class TestTaskPermissions:
    """Tests pour les permissions des tâches"""

    def test_member_can_view_project_tasks(self, student_client, project_with_student, task):
        """Un membre peut voir les tâches du projet"""
        # Ajouter la tâche au projet avec étudiant
        task.project = project_with_student
        task.save()

        response = student_client.get('/api/tasks/')
        assert response.status_code == status.HTTP_200_OK


@pytest.mark.django_db
class TestStatistics:
    """Tests pour les statistiques"""

    def test_professor_statistics_with_prime(self, professor_authenticated_client, professor_user, project):
        """Test des statistiques avec prime pour professeur"""
        # Créer 10 tâches complétées à temps
        for i in range(10):
            deadline = timezone.now() + timedelta(days=7)
            Task.objects.create(
                title=f'Tâche {i}',
                description='Test',
                deadline=deadline,
                status='done',
                completed_at=timezone.now(),  # Complété avant deadline
                date_fin_reelle=timezone.now(),  # IMPORTANT: Requis pour calcul primes ESMT
                project=project,
                assigned_to=professor_user
            )

        response = professor_authenticated_client.get('/api/users/statistics/')
        assert response.status_code == status.HTTP_200_OK
        assert response.data['percentage'] == 100
        assert response.data['prime'] == 100000

    def test_student_no_prime(self, student_client, project_with_student, student_user):
        """Les étudiants n'ont pas de prime"""
        # Créer des tâches
        for i in range(5):
            Task.objects.create(
                title=f'Tâche {i}',
                description='Test',
                deadline=timezone.now() + timedelta(days=7),
                status='done',
                completed_at=timezone.now(),
                date_fin_reelle=timezone.now(),  # Ajout pour cohérence
                project=project_with_student,
                assigned_to=student_user
            )

        response = student_client.get('/api/users/statistics/')
        assert response.status_code == status.HTTP_200_OK
        assert response.data['prime'] == 0  # Pas de prime pour étudiants

