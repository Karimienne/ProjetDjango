from rest_framework import permissions


class IsRoomParticipant(permissions.BasePermission):
    """
    Permission qui autorise uniquement les participants d'une salle de chat
    à voir les messages et envoyer des messages.
    """
    message = "Vous devez être participant de cette salle pour accéder à cette ressource."

    def has_object_permission(self, request, view, obj):
        return request.user in obj.participants.all()


class CanManageRoomMembers(permissions.BasePermission):
    """
    Permission pour gérer les membres d'une salle:
    - Le créateur du projet associé peut ajouter/retirer des membres
    - Les participants peuvent rejoindre/quitter
    """
    message = "Vous n'avez pas les droits pour gérer les membres de cette salle."

    def has_object_permission(self, request, view, obj):
        # Permettre les actions de join/leave aux participants
        if view.action in ['join', 'leave']:
            return True

        # Pour add_member/remove_member, vérifier si projet existe
        if obj.project and obj.project.creator == request.user:
            return True

        # Sinon, on permet à n'importe quel participant
        return request.user in obj.participants.all()

