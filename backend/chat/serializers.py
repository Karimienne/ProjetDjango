from rest_framework import serializers
from .models import ChatRoom, Message, DirectMessage
from users.serializers import UserSerializer


class MessageSerializer(serializers.ModelSerializer):
    sender_detail = UserSerializer(source='sender', read_only=True)

    class Meta:
        model = Message
        fields = ['id', 'room', 'sender', 'sender_detail', 'content', 'created_at', 'is_read']
        read_only_fields = ['id', 'sender', 'created_at']


class ChatRoomSerializer(serializers.ModelSerializer):
    participants_detail = UserSerializer(source='participants', many=True, read_only=True)
    last_message = serializers.SerializerMethodField()

    class Meta:
        model = ChatRoom
        fields = ['id', 'name', 'project', 'participants', 'participants_detail', 'last_message', 'created_at']
        read_only_fields = ['id', 'created_at']

    def validate_name(self, value):
        """Valider que le nom n'est pas vide"""
        if not value or not value.strip():
            raise serializers.ValidationError("Le nom de la salle est requis et ne peut pas être vide.")
        return value

    def get_last_message(self, obj):
        last = obj.messages.last()
        if last:
            return MessageSerializer(last).data
        return None


class DirectMessageSerializer(serializers.ModelSerializer):
    sender_detail = UserSerializer(source='sender', read_only=True)
    receiver_detail = UserSerializer(source='receiver', read_only=True)

    class Meta:
        model = DirectMessage
        fields = ['id', 'sender', 'sender_detail', 'receiver', 'receiver_detail', 'content', 'created_at', 'is_read']
        read_only_fields = ['id', 'sender', 'created_at']

    def validate(self, data):
        """Valider le message direct"""
        if not data.get('content') or not data['content'].strip():
            raise serializers.ValidationError({"content": "Le contenu du message ne peut pas être vide."})

        if not data.get('receiver'):
            raise serializers.ValidationError({"receiver": "Le destinataire est requis."})

        return data


class SendMessageSerializer(serializers.Serializer):
    content = serializers.CharField(required=True)
    room_id = serializers.IntegerField(required=False)
    receiver_id = serializers.IntegerField(required=False)

    def validate(self, data):
        if not data.get('room_id') and not data.get('receiver_id'):
            raise serializers.ValidationError("room_id ou receiver_id est requis")
        return data

