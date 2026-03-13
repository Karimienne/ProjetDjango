import django_filters
from .models import Task


class TaskFilter(django_filters.FilterSet):
    """
    Filtres avancés pour les tâches
    """
    # Filtre par statut
    status = django_filters.ChoiceFilter(choices=Task.STATUS_CHOICES)

    # Filtre par projet
    project = django_filters.NumberFilter(field_name='project__id')
    project_name = django_filters.CharFilter(field_name='project__name', lookup_expr='icontains')

    # Filtre par utilisateur assigné
    assigned_to = django_filters.NumberFilter(field_name='assigned_to__id')
    assigned_to_username = django_filters.CharFilter(field_name='assigned_to__username', lookup_expr='icontains')

    # Filtre par date limite
    deadline_from = django_filters.DateTimeFilter(field_name='deadline', lookup_expr='gte')
    deadline_to = django_filters.DateTimeFilter(field_name='deadline', lookup_expr='lte')

    # Filtre pour les tâches en retard (non terminées avec deadline dépassée)
    is_overdue = django_filters.BooleanFilter(method='filter_overdue')

    # Filtre par titre (recherche)
    title = django_filters.CharFilter(lookup_expr='icontains')

    # Filtre par période (trimestre/année)
    period = django_filters.CharFilter(method='filter_period')

    class Meta:
        model = Task
        fields = ['status', 'project', 'assigned_to', 'title']

    def filter_overdue(self, queryset, name, value):
        """Filtre les tâches en retard"""
        from django.utils import timezone
        now = timezone.now()

        if value:
            # Tâches non terminées avec deadline dépassée
            return queryset.filter(deadline__lt=now).exclude(status='done')
        else:
            # Tâches dans les temps ou terminées
            return queryset.filter(deadline__gte=now) | queryset.filter(status='done')

    def filter_period(self, queryset, name, value):
        """Filtre par période (quarter ou year)"""
        from django.utils import timezone
        now = timezone.now()

        if value == 'year':
            return queryset.filter(deadline__year=now.year)
        elif value == 'quarter':
            current_month = now.month
            quarter = (current_month - 1) // 3 + 1
            start_month = ((quarter - 1) * 3) + 1
            return queryset.filter(
                deadline__month__gte=start_month,
                deadline__month__lt=start_month + 3,
                deadline__year=now.year
            )
        return queryset

