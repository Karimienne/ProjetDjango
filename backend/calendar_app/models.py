from django.db import models
from django.conf import settings
from tasks.models import Task
from projects.models import Project


class CalendarEvent(models.Model):
    """Evenement de calendrier lie a une tache ou un projet"""

    EVENT_TYPE_CHOICES = (
        ('task_deadline', 'Deadline de tache'),
        ('project_milestone', 'Jalon de projet'),
        ('meeting', 'Reunion'),
        ('reminder', 'Rappel'),
    )

    title = models.CharField(max_length=255)
    description = models.TextField(blank=True, default='')
    event_type = models.CharField(max_length=50, choices=EVENT_TYPE_CHOICES, default='reminder')

    start_datetime = models.DateTimeField()
    end_datetime = models.DateTimeField(null=True, blank=True)
    all_day = models.BooleanField(default=False)

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='calendar_events'
    )

    task = models.ForeignKey(
        Task,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='calendar_events'
    )

    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='calendar_events'
    )

    google_event_id = models.CharField(max_length=255, blank=True, null=True)

    color = models.CharField(max_length=7, default='#3788d8')

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['start_datetime']

    def __str__(self):
        return f"{self.title} - {self.start_datetime.strftime('%d/%m/%Y')}"

