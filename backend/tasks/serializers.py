from rest_framework import serializers
from django.utils import timezone
from .models import Task
from users.models import User


class TaskSerializer(serializers.ModelSerializer):
    """Serializer complet pour les tâches avec validation des règles métier"""

    assigned_to_name = serializers.ReadOnlyField(source='assigned_to.username')
    project_name = serializers.ReadOnlyField(source='project.name')
    is_overdue = serializers.SerializerMethodField()

    class Meta:
        model = Task
        fields = [
            'id', 'title', 'description', 'deadline', 'status',
            'project', 'project_name', 'assigned_to', 'assigned_to_name',
            'created_at', 'completed_at', 'is_overdue'
        ]
        read_only_fields = ['created_at', 'completed_at']

    def get_is_overdue(self, obj):
        """Vérifie si la tâche est en retard"""
        if obj.status != 'done' and obj.deadline:
            return timezone.now() > obj.deadline
        return False

    def validate(self, data):
        """
        Validation des règles métier:
        - Un étudiant ne peut pas assigner un professeur à une tâche
        """
        request = self.context.get('request')
        if request and request.user:
            assigned_to = data.get('assigned_to')

            # Si l'utilisateur est un étudiant et essaie d'assigner un professeur
            if (request.user.role == 'student' and
                assigned_to and
                assigned_to.role == 'professor'):
                raise serializers.ValidationError({
                    'assigned_to': "Un étudiant ne peut pas assigner une tâche à un professeur."
                })

        return data

    def update(self, instance, validated_data):
        """Mise à jour avec gestion automatique de completed_at et date_fin_reelle (ESMT)"""
        old_status = instance.status
        new_status = validated_data.get('status', old_status)

        # Si la tâche passe à "done", on enregistre la date de complétion
        if new_status == 'done' and old_status != 'done':
            validated_data['completed_at'] = timezone.now()
            validated_data['date_fin_reelle'] = timezone.now()  # Pour calcul primes ESMT
        # Si on repasse de "done" à autre chose, on efface les dates
        elif new_status != 'done' and old_status == 'done':
            validated_data['completed_at'] = None
            validated_data['date_fin_reelle'] = None

        return super().update(instance, validated_data)


class TaskCreateSerializer(serializers.ModelSerializer):
    """Serializer pour la création de tâches avec validation simplifiée"""

    class Meta:
        model = Task
        fields = ['id', 'title', 'description', 'deadline', 'status', 'project', 'assigned_to']
        extra_kwargs = {
            'description': {'required': False, 'allow_blank': True},
        }

    def validate(self, data):
        """Validation des règles métier"""
        request = self.context.get('request')
        if request and request.user:
            assigned_to = data.get('assigned_to')

            # Un étudiant ne peut pas assigner un professeur
            if (request.user.role == 'student' and
                assigned_to and
                assigned_to.role == 'professor'):
                raise serializers.ValidationError({
                    'assigned_to': "Un étudiant ne peut pas assigner une tâche à un professeur."
                })

        return data
