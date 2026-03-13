from django.utils import timezone

from rest_framework import viewsets, status, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend

from .models import Task
from .serializers import TaskSerializer, TaskCreateSerializer
from .filters import TaskFilter
from projects.models import Project
from projects.permissions import IsTaskOwnerOrProjectCreator, CanCreateTask


class TaskViewSet(viewsets.ModelViewSet):
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated, CanCreateTask]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_class = TaskFilter
    search_fields = ['title', 'description']
    ordering_fields = ['deadline', 'created_at', 'status']
    ordering = ['-created_at']

    def get_queryset(self):
        user = self.request.user
        queryset = Task.objects.filter(
            project__in=Project.objects.filter(creator=user) |
            Project.objects.filter(members=user)
        ).distinct()

        project_id = self.request.query_params.get('project', None)
        if project_id:
            queryset = queryset.filter(project_id=project_id)

        return queryset.select_related('project', 'assigned_to')

    def get_serializer_class(self):
        if self.action == 'create':
            return TaskCreateSerializer
        return TaskSerializer

    def get_permissions(self):
        if self.action in ['update', 'partial_update', 'destroy']:
            return [IsAuthenticated(), IsTaskOwnerOrProjectCreator()]
        return [IsAuthenticated()]

    @action(detail=False, methods=['get'])
    def my_tasks(self, request):
        tasks = Task.objects.filter(assigned_to=request.user).select_related('project', 'assigned_to')
        serializer = self.get_serializer(tasks, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def overdue(self, request):
        tasks = Task.objects.filter(
            assigned_to=request.user,
            deadline__lt=timezone.now()
        ).exclude(status='done').select_related('project', 'assigned_to')
        serializer = self.get_serializer(tasks, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def by_project(self, request):
        project_id = request.query_params.get('project_id')
        if not project_id:
            return Response({'error': 'project_id est requis'}, status=status.HTTP_400_BAD_REQUEST)

        tasks = self.get_queryset().filter(project_id=project_id)
        serializer = self.get_serializer(tasks, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['post'])
    def update_status(self, request, pk=None):
        task = self.get_object()
        new_status = request.data.get('status')

        if new_status not in ['todo', 'in_progress', 'done']:
            return Response({'error': 'Statut invalide'}, status=status.HTTP_400_BAD_REQUEST)

        old_status = task.status
        task.status = new_status

        if new_status == 'done' and old_status != 'done':
            task.completed_at = timezone.now()
            task.date_fin_reelle = timezone.now()
        elif new_status != 'done':
            task.completed_at = None
            task.date_fin_reelle = None

        task.save()
        serializer = self.get_serializer(task)
        return Response(serializer.data)
