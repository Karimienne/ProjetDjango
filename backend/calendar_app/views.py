from django.utils import timezone
from datetime import timedelta

from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend

from .models import CalendarEvent
from .serializers import CalendarEventSerializer, CalendarEventCreateSerializer
from tasks.models import Task
from projects.models import Project


class CalendarEventViewSet(viewsets.ModelViewSet):
    """ViewSet pour les evenements du calendrier"""

    serializer_class = CalendarEventSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['event_type', 'task', 'project']

    def get_queryset(self):
        return CalendarEvent.objects.filter(user=self.request.user)

    def get_serializer_class(self):
        if self.action == 'create':
            return CalendarEventCreateSerializer
        return CalendarEventSerializer

    @action(detail=False, methods=['get'])
    def month(self, request):
        """Recuperer les evenements pour un mois specifique"""
        year = request.query_params.get('year', timezone.now().year)
        month = request.query_params.get('month', timezone.now().month)

        events = self.get_queryset().filter(
            start_datetime__year=year,
            start_datetime__month=month
        )
        serializer = self.get_serializer(events, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def week(self, request):
        """Recuperer les evenements de la semaine en cours"""
        now = timezone.now()
        start_week = now - timedelta(days=now.weekday())
        end_week = start_week + timedelta(days=7)

        events = self.get_queryset().filter(
            start_datetime__gte=start_week,
            start_datetime__lt=end_week
        )
        serializer = self.get_serializer(events, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def upcoming(self, request):
        """Recuperer les evenements a venir (7 prochains jours)"""
        now = timezone.now()
        week_later = now + timedelta(days=7)

        events = self.get_queryset().filter(
            start_datetime__gte=now,
            start_datetime__lte=week_later
        )
        serializer = self.get_serializer(events, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['post'])
    def sync_tasks(self, request):
        """Synchroniser les taches avec le calendrier"""
        user = request.user
        tasks = Task.objects.filter(assigned_to=user)

        created_count = 0
        for task in tasks:
            existing = CalendarEvent.objects.filter(
                user=user,
                task=task,
                event_type='task_deadline'
            ).exists()

            if not existing:
                CalendarEvent.objects.create(
                    user=user,
                    task=task,
                    project=task.project,
                    title=f"Deadline: {task.title}",
                    description=task.description,
                    event_type='task_deadline',
                    start_datetime=task.deadline,
                    color=self._get_status_color(task.status)
                )
                created_count += 1

        return Response({
            'message': f'{created_count} evenement(s) cree(s)',
            'count': created_count
        })

    def _get_status_color(self, status):
        colors = {
            'todo': '#f59e0b',
            'in_progress': '#3b82f6',
            'done': '#10b981'
        }
        return colors.get(status, '#6b7280')

    @action(detail=False, methods=['get'])
    def range(self, request):
        """Recuperer les evenements dans une plage de dates"""
        start = request.query_params.get('start')
        end = request.query_params.get('end')

        if not start or not end:
            return Response(
                {'error': 'Les parametres start et end sont requis'},
                status=status.HTTP_400_BAD_REQUEST
            )

        events = self.get_queryset().filter(
            start_datetime__gte=start,
            start_datetime__lte=end
        )
        serializer = self.get_serializer(events, many=True)
        return Response(serializer.data)

