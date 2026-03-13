from django.db import models
from django.conf import settings
from projects.models import Project


class Task(models.Model):

    STATUS_CHOICES = (
        ('todo', 'À faire'),
        ('in_progress', 'En cours'),
        ('done', 'Terminé'),
    )

    title = models.CharField(max_length=200)
    description = models.TextField(blank=True, default='')

    deadline = models.DateTimeField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='todo'
    )

    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        related_name='tasks'
    )

    assigned_to = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='assigned_tasks'
    )

    created_at = models.DateTimeField(auto_now_add=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    date_fin_reelle = models.DateTimeField(
        null=True,
        blank=True,
        verbose_name="Date de fin réelle",
        help_text="Date réelle de complétion de la tâche (pour calcul des primes)"
    )

    def __str__(self):
        return self.title

    def is_completed_on_time(self):
        """Vérifie si la tâche a été terminée dans les délais (pour système de primes ESMT)"""
        if self.status == 'done' and self.date_fin_reelle:
            return self.date_fin_reelle <= self.deadline
        return None

    def is_late(self):
        """Vérifie si la tâche est en retard"""
        from django.utils import timezone
        if self.status != 'done' and self.deadline < timezone.now():
            return True
        return False
