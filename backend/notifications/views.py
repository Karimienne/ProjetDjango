from django.core.mail import send_mail
from django.conf import settings
from django.utils import timezone
from datetime import timedelta

from rest_framework import viewsets, status
from rest_framework.decorators import action, api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from .models import Notification
from .serializers import NotificationSerializer
from tasks.models import Task


class NotificationViewSet(viewsets.ModelViewSet):
    """ViewSet pour les notifications utilisateur"""

    serializer_class = NotificationSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Notification.objects.filter(user=self.request.user)

    @action(detail=False, methods=['get'], pagination_class=None)
    def unread(self, request):
        """Récupérer les notifications non lues"""
        notifications = self.get_queryset().filter(is_read=False)
        serializer = self.get_serializer(notifications, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def unread_count(self, request):
        """Retourner le nombre exact de notifications non lues"""
        count = self.get_queryset().filter(is_read=False).count()
        return Response({'unread_count': count})

    @action(detail=False, methods=['post'])
    def mark_all_read(self, request):
        """Marquer toutes les notifications comme lues"""
        self.get_queryset().update(is_read=True)
        return Response({'message': 'Toutes les notifications sont marquees comme lues.'})

    @action(detail=True, methods=['post'])
    def mark_read(self, request, pk=None):
        """Marquer une notification comme lue"""
        notification = self.get_object()
        notification.is_read = True
        notification.save()
        return Response({'message': 'Notification marquee comme lue.'})


def send_deadline_reminder(task):
    """Envoie un email de rappel pour une tache proche de sa deadline"""
    subject = f"[ESMT] Rappel: Tache '{task.title}' bientot a echeance"
    message = f"""Bonjour {task.assigned_to.username},

Ceci est un rappel automatique concernant la tache suivante:

Titre: {task.title}
Description: {task.description}
Date limite: {task.deadline.strftime('%d/%m/%Y a %H:%M')}
Projet: {task.project.name}

N'oubliez pas de terminer cette tache dans les delais.

Cordialement,
L'equipe ESMT"""

    try:
        send_mail(
            subject=subject,
            message=message,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[task.assigned_to.email],
            fail_silently=False
        )
        Notification.objects.create(
            user=task.assigned_to,
            task=task,
            notification_type='deadline_reminder',
            title=f"Rappel: {task.title}",
            message=f"La tache '{task.title}' arrive a echeance le {task.deadline.strftime('%d/%m/%Y')}.",
            is_email_sent=True
        )
        return True
    except Exception:
        return False


def check_upcoming_deadlines():
    """Verifie les taches avec deadline dans les 24h ou 48h et envoie des rappels."""
    now = timezone.now()
    deadline_48h = now + timedelta(hours=48)

    upcoming_tasks = Task.objects.filter(
        status__in=['todo', 'in_progress'],
        deadline__gt=now,
        deadline__lte=deadline_48h
    ).select_related('assigned_to', 'project')

    sent_count = 0
    for task in upcoming_tasks:
        existing = Notification.objects.filter(
            task=task,
            notification_type='deadline_reminder',
            created_at__date=now.date()
        ).exists()

        if not existing and send_deadline_reminder(task):
            sent_count += 1

    return sent_count


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def trigger_reminders(request):
    """Declencher manuellement l'envoi des rappels (admin seulement)."""
    if not request.user.is_staff:
        return Response(
            {'error': 'Seuls les administrateurs peuvent declencher les rappels.'},
            status=status.HTTP_403_FORBIDDEN
        )
    count = check_upcoming_deadlines()
    return Response({'message': f'{count} rappel(s) envoye(s).'})
