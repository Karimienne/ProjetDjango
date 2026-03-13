from rest_framework import serializers
from .models import CalendarEvent
from tasks.serializers import TaskSerializer
from projects.serializers import ProjectSerializer


class CalendarEventSerializer(serializers.ModelSerializer):
    task_detail = TaskSerializer(source='task', read_only=True)
    project_detail = ProjectSerializer(source='project', read_only=True)

    class Meta:
        model = CalendarEvent
        fields = [
            'id', 'title', 'description', 'event_type',
            'start_datetime', 'end_datetime', 'all_day',
            'user', 'task', 'project', 'task_detail', 'project_detail',
            'google_event_id', 'color', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'user', 'created_at', 'updated_at']


class CalendarEventCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = CalendarEvent
        fields = [
            'title', 'description', 'event_type',
            'start_datetime', 'end_datetime', 'all_day',
            'task', 'project', 'color'
        ]

    def validate(self, data):
        # Valider que le titre est présent
        if not data.get('title'):
            raise serializers.ValidationError({"title": "Le titre est requis."})

        # Valider les dates
        start = data.get('start_datetime')
        end = data.get('end_datetime')

        if start and end and end <= start:
            raise serializers.ValidationError({
                "end_datetime": "La date de fin doit être après la date de début."
            })

        # Valider la couleur
        if data.get('color'):
            color = data['color']
            if not (color.startswith('#') and len(color) == 7):
                raise serializers.ValidationError({
                    "color": "La couleur doit être au format #RRGGBB."
                })

        return data

    def create(self, validated_data):
        validated_data['user'] = self.context['request'].user
        return super().create(validated_data)

