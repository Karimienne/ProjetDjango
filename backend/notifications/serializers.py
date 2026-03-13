from rest_framework import serializers
from .models import Notification


class NotificationSerializer(serializers.ModelSerializer):
    task_title = serializers.ReadOnlyField(source='task.title')

    class Meta:
        model = Notification
        fields = [
            'id', 'notification_type', 'title', 'message',
            'task', 'task_title', 'is_read', 'is_email_sent', 'created_at'
        ]
        read_only_fields = ['notification_type', 'title', 'message', 'task', 'is_email_sent', 'created_at']
