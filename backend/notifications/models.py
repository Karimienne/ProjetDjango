from django.db import models
from django.conf import settings
from tasks.models import Task


class Notification(models.Model):
    """Modèle pour les notifications de rappel"""

    TYPE_CHOICES = (
        ('deadline_reminder', 'Rappel de deadline'),
        ('task_assigned', 'Tache assignee'),
        ('task_completed', 'Tache terminee'),
        ('project_invite', 'Invitation au projet'),
    )

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='notifications'
    )
    task = models.ForeignKey(Task, on_delete=models.CASCADE, null=True, blank=True)
    notification_type = models.CharField(max_length=50, choices=TYPE_CHOICES)
    title = models.CharField(max_length=255)
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    is_email_sent = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.notification_type} - {self.user.username}"
