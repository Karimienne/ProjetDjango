from rest_framework import serializers
from .models import Project
from users.serializers import UserSerializer


class ProjectSerializer(serializers.ModelSerializer):
    """Serializer de base pour les projets"""
    creator_name = serializers.ReadOnlyField(source='creator.username')
    members_count = serializers.SerializerMethodField()
    tasks_count = serializers.SerializerMethodField()
    completed_tasks_count = serializers.SerializerMethodField()

    class Meta:
        model = Project
        fields = [
            'id', 'name', 'description', 'creator', 'creator_name',
            'members', 'members_count', 'tasks_count', 'completed_tasks_count',
            'created_at'
        ]
        read_only_fields = ['creator', 'created_at']
        extra_kwargs = {
            'description': {'required': False, 'allow_blank': True},
            'members': {'required': False}
        }

    def get_members_count(self, obj):
        return obj.members.count()

    def get_tasks_count(self, obj):
        return obj.tasks.count()

    def get_completed_tasks_count(self, obj):
        return obj.tasks.filter(status='done').count()


class ProjectDetailSerializer(serializers.ModelSerializer):
    """Serializer détaillé pour un seul projet avec tâches et membres"""
    creator_name = serializers.ReadOnlyField(source='creator.username')
    creator_details = UserSerializer(source='creator', read_only=True)
    members_details = UserSerializer(source='members', many=True, read_only=True)
    tasks = serializers.SerializerMethodField()
    statistics = serializers.SerializerMethodField()

    class Meta:
        model = Project
        fields = [
            'id', 'name', 'description', 'creator', 'creator_name',
            'creator_details', 'members', 'members_details', 'tasks',
            'statistics', 'created_at'
        ]
        read_only_fields = ['creator', 'created_at']

    def get_tasks(self, obj):
        from tasks.serializers import TaskSerializer
        tasks = obj.tasks.all().select_related('assigned_to')
        return TaskSerializer(tasks, many=True).data

    def get_statistics(self, obj):
        """Retourne les statistiques du projet"""
        total = obj.tasks.count()
        done = obj.tasks.filter(status='done').count()
        in_progress = obj.tasks.filter(status='in_progress').count()
        todo = obj.tasks.filter(status='todo').count()

        return {
            'total': total,
            'done': done,
            'in_progress': in_progress,
            'todo': todo,
            'completion_percentage': round((done / total * 100) if total > 0 else 0, 2)
        }
