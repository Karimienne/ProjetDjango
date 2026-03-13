from django.db.models import Q

from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from .models import ChatRoom, Message, DirectMessage
from .serializers import (
    ChatRoomSerializer,
    MessageSerializer,
    DirectMessageSerializer,
    SendMessageSerializer
)
from .permissions import IsRoomParticipant, CanManageRoomMembers
from users.serializers import UserSerializer


class ChatRoomViewSet(viewsets.ModelViewSet):
    """ViewSet pour les salles de chat"""

    serializer_class = ChatRoomSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return ChatRoom.objects.filter(participants=self.request.user)

    def create(self, request, *args, **kwargs):
        """Créer une nouvelle salle de chat avec validation"""
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        headers = self.get_success_headers(serializer.data)
        return Response(serializer.data, status=status.HTTP_201_CREATED, headers=headers)

    def perform_create(self, serializer):
        """Ajouter l'utilisateur courant comme participant lors de la création"""
        room = serializer.save()
        room.participants.add(self.request.user)

    @action(detail=True, methods=['get'])
    def messages(self, request, pk=None):
        """Recuperer les messages d'une salle"""
        room = self.get_object()
        messages = Message.objects.filter(room=room).order_by('-created_at')[:50]
        messages = list(reversed(messages))
        serializer = MessageSerializer(messages, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['post'])
    def send_message(self, request, pk=None):
        """Envoyer un message dans une salle"""
        room = self.get_object()
        content = request.data.get('content')

        if not content:
            return Response(
                {'error': 'Le contenu du message est requis'},
                status=status.HTTP_400_BAD_REQUEST
            )

        message = Message.objects.create(
            room=room,
            sender=request.user,
            content=content
        )
        serializer = MessageSerializer(message)
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    @action(detail=True, methods=['post'])
    def join(self, request, pk=None):
        """Rejoindre une salle de chat"""
        room = self.get_object()
        room.participants.add(request.user)
        return Response({'message': 'Vous avez rejoint la salle'})

    @action(detail=True, methods=['post'])
    def leave(self, request, pk=None):
        """Quitter une salle de chat"""
        room = self.get_object()
        room.participants.remove(request.user)
        return Response({'message': 'Vous avez quitte la salle'})

    @action(detail=True, methods=['post'])
    def add_member(self, request, pk=None):
        """Ajouter un membre à une salle de chat"""
        room = self.get_object()
        user_id = request.data.get('user_id')

        if not user_id:
            return Response(
                {'error': 'user_id est requis'},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            from users.models import User
            user = User.objects.get(id=user_id)
            room.participants.add(user)
            return Response({
                'message': f'{user.username} a été ajouté à la salle',
                'user': UserSerializer(user).data
            })
        except Exception as e:
            return Response(
                {'error': f'Erreur: {str(e)}'},
                status=status.HTTP_400_BAD_REQUEST
            )

    @action(detail=True, methods=['post'])
    def remove_member(self, request, pk=None):
        """Retirer un membre d'une salle de chat"""
        room = self.get_object()
        user_id = request.data.get('user_id')

        if not user_id:
            return Response(
                {'error': 'user_id est requis'},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            from users.models import User
            user = User.objects.get(id=user_id)
            room.participants.remove(user)
            return Response({'message': f'{user.username} a été retiré de la salle'})
        except Exception as e:
            return Response(
                {'error': f'Erreur: {str(e)}'},
                status=status.HTTP_400_BAD_REQUEST
            )

    @action(detail=True, methods=['get'])
    def members(self, request, pk=None):
        """Obtenir les membres d'une salle"""
        room = self.get_object()
        serializer = UserSerializer(room.participants.all(), many=True, context={'request': request})
        return Response(serializer.data)


class DirectMessageViewSet(viewsets.ModelViewSet):
    """ViewSet pour les messages prives"""

    serializer_class = DirectMessageSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return DirectMessage.objects.filter(
            Q(sender=self.request.user) | Q(receiver=self.request.user)
        )

    def create(self, request, *args, **kwargs):
        """Créer/envoyer un nouveau message direct"""
        receiver_id = request.data.get('receiver')
        content = request.data.get('content')

        if not receiver_id or not content:
            return Response(
                {'error': 'receiver et content sont requis'},
                status=status.HTTP_400_BAD_REQUEST
            )

        message = DirectMessage.objects.create(
            sender=request.user,
            receiver_id=receiver_id,
            content=content
        )
        serializer = DirectMessageSerializer(message)
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    @action(detail=False, methods=['get'])
    def conversation(self, request):
        """Recuperer la conversation avec un utilisateur"""
        user_id = request.query_params.get('user_id')

        if not user_id:
            return Response(
                {'error': 'user_id est requis'},
                status=status.HTTP_400_BAD_REQUEST
            )

        messages = DirectMessage.objects.filter(
            (Q(sender=request.user) & Q(receiver_id=user_id)) |
            (Q(sender_id=user_id) & Q(receiver=request.user))
        ).order_by('-created_at')[:50]

        messages = list(reversed(messages))
        serializer = DirectMessageSerializer(messages, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['post'])
    def send(self, request):
        """Envoyer un message prive"""
        receiver_id = request.data.get('receiver_id')
        content = request.data.get('content')

        if not receiver_id or not content:
            return Response(
                {'error': 'receiver_id et content sont requis'},
                status=status.HTTP_400_BAD_REQUEST
            )

        message = DirectMessage.objects.create(
            sender=request.user,
            receiver_id=receiver_id,
            content=content
        )
        serializer = DirectMessageSerializer(message)
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    @action(detail=False, methods=['get'])
    def unread_count(self, request):
        """Nombre de messages non lus"""
        count = DirectMessage.objects.filter(
            receiver=request.user,
            is_read=False
        ).count()
        return Response({'unread_count': count})

    @action(detail=False, methods=['post'])
    def mark_read(self, request):
        """Marquer les messages d'une conversation comme lus"""
        sender_id = request.data.get('sender_id')

        if not sender_id:
            return Response(
                {'error': 'sender_id est requis'},
                status=status.HTTP_400_BAD_REQUEST
            )

        DirectMessage.objects.filter(
            sender_id=sender_id,
            receiver=request.user,
            is_read=False
        ).update(is_read=True)

        return Response({'message': 'Messages marques comme lus'})
