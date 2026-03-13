from rest_framework import permissions


class IsProjectCreator(permissions.BasePermission):
    """
    Permission qui autorise uniquement le créateur du projet
    à effectuer certaines actions (supprimer, ajouter/supprimer membres).
    """
    message = "Seul le créateur du projet peut effectuer cette action."

    def has_object_permission(self, request, view, obj):
        # Lecture autorisée pour tous les membres
        if request.method in permissions.SAFE_METHODS:
            return obj.creator == request.user or request.user in obj.members.all()

        # Modification/suppression uniquement pour le créateur
        return obj.creator == request.user


class IsProjectMember(permissions.BasePermission):
    """
    Permission qui autorise les membres du projet (créateur inclus).
    """
    message = "Vous devez être membre du projet pour accéder à cette ressource."

    def has_object_permission(self, request, view, obj):
        return obj.creator == request.user or request.user in obj.members.all()


class IsTaskOwnerOrProjectCreator(permissions.BasePermission):
    """
    Permission pour les tâches:
    - L'utilisateur assigné peut modifier le statut de sa tâche
    - Le créateur du projet peut tout faire
    """
    message = "Vous n'avez pas les droits pour modifier cette tâche."

    def has_object_permission(self, request, view, obj):
        # Lecture autorisée pour le créateur du projet et l'assigné
        if request.method in permissions.SAFE_METHODS:
            return (obj.assigned_to == request.user or
                    obj.project.creator == request.user or
                    request.user in obj.project.members.all())

        # Le créateur du projet peut tout modifier
        if obj.project.creator == request.user:
            return True

        # L'utilisateur assigné peut modifier seulement sa tâche
        if obj.assigned_to == request.user:
            # Si c'est une mise à jour partielle (PATCH), on vérifie les champs modifiés
            if request.method == 'PATCH':
                allowed_fields = {'status'}
                requested_fields = set(request.data.keys())
                # Permettre la mise à jour du statut uniquement
                return requested_fields.issubset(allowed_fields) or requested_fields.issubset({'status', 'completed_at'})
            return True

        return False


class CanCreateTask(permissions.BasePermission):
    """
    Permission pour créer une tâche:
    - Seul le créateur du projet peut créer des tâches
    """
    message = "Seul le créateur du projet peut créer des tâches."

    def has_permission(self, request, view):
        if request.method == 'POST':
            from projects.models import Project
            project_id = request.data.get('project')
            if project_id:
                try:
                    project = Project.objects.get(id=project_id)
                    return project.creator == request.user
                except Project.DoesNotExist:
                    return False
            return False
        return True

