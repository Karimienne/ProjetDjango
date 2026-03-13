from django.db.models import F
from django.utils import timezone

from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated, AllowAny

from .models import User
from .serializers import (
    UserSerializer,
    UserRegistrationSerializer,
    UserProfileUpdateSerializer,
    ChangePasswordSerializer,
    UserStatsSerializer
)
from tasks.models import Task


def calculate_user_statistics(user, period='all'):
    now = timezone.now()
    tasks = Task.objects.filter(assigned_to=user)

    if period == 'year':
        tasks = tasks.filter(deadline__year=now.year)
    elif period == 'quarter':
        current_month = now.month
        quarter = (current_month - 1) // 3 + 1
        start_month = ((quarter - 1) * 3) + 1
        tasks = tasks.filter(
            deadline__month__gte=start_month,
            deadline__month__lt=start_month + 3,
            deadline__year=now.year
        )

    total_tasks = tasks.count()
    completed_tasks = tasks.filter(status='done')
    completed_count = completed_tasks.count()
    on_time_tasks = completed_tasks.filter(date_fin_reelle__lte=F('deadline'))
    on_time_count = on_time_tasks.count()

    percentage = 0
    if total_tasks > 0:
        percentage = (on_time_count / total_tasks) * 100

    prime = 0
    if user.role == 'professor':
        if percentage == 100:
            prime = 100000
        elif percentage >= 90:
            prime = 30000

    return {
        'total_tasks': total_tasks,
        'completed_count': completed_count,
        'on_time_count': on_time_count,
        'percentage': round(percentage, 2),
        'prime': prime
    }


class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        queryset = User.objects.all()
        role = self.request.query_params.get('role', None)
        if role:
            queryset = queryset.filter(role=role)
        return queryset

    @action(detail=False, methods=['get', 'put', 'patch'])
    def profile(self, request):
        user = request.user
        if request.method == 'GET':
            serializer = UserSerializer(user, context={'request': request})
            return Response(serializer.data)
        else:
            serializer = UserProfileUpdateSerializer(user, data=request.data, partial=True)
            if serializer.is_valid():
                serializer.save()
                return Response(UserSerializer(user, context={'request': request}).data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @action(detail=False, methods=['post'])
    def change_password(self, request):
        serializer = ChangePasswordSerializer(data=request.data, context={'request': request})
        if serializer.is_valid():
            request.user.set_password(serializer.validated_data['new_password'])
            request.user.save()
            return Response({'message': 'Mot de passe mis a jour.'})
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @action(detail=False, methods=['get'])
    def statistics(self, request):
        period = request.query_params.get('period', 'all')
        stats = calculate_user_statistics(request.user, period)
        stats['period'] = period
        serializer = UserStatsSerializer(stats)
        return Response(serializer.data)


class RegisterAPIView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = UserRegistrationSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            return Response(UserSerializer(user).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
