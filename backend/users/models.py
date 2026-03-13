from django.contrib.auth.models import AbstractUser
from django.db import models


def default_avatar_path():
    return 'avatars/default.svg'


class User(AbstractUser):

    ROLE_CHOICES = (
        ('student', 'Etudiant'),
        ('professor', 'Professeur'),
    )

    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='student')
    avatar = models.ImageField(upload_to='avatars/', null=True, blank=True)
    bio = models.TextField(blank=True, default='')
    phone = models.CharField(max_length=20, blank=True, default='')

    def __str__(self):
        return self.username

    def get_avatar_url(self):
        if self.avatar:
            return self.avatar.url
        return '/media/avatars/default.svg'
