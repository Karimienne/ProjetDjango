from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.http import JsonResponse
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from rest_framework.routers import DefaultRouter
from rest_framework.permissions import AllowAny

from projects.views import ProjectViewSet
from tasks.views import TaskViewSet
from users.views import UserViewSet, RegisterAPIView
from notifications.views import NotificationViewSet, trigger_reminders
from calendar_app.views import CalendarEventViewSet
from chat.views import ChatRoomViewSet, DirectMessageViewSet


# Créer des vues avec permission AllowAny pour l'authentification
class PublicTokenObtainPairView(TokenObtainPairView):
    permission_classes = [AllowAny]

class PublicTokenRefreshView(TokenRefreshView):
    permission_classes = [AllowAny]


def api_root(request):
    return JsonResponse({
        'message': 'API Django REST - Gestion de Projets ESMT',
        'endpoints': {
            'admin': '/admin/',
            'authentification': '/api/authentification/',
            'token_refresh': '/api/token/refresh/',
            'inscription': '/api/inscription/',
            'projets': '/api/projets/',
            'taches': '/api/taches/',
            'utilisateurs': '/api/utilisateurs/',
            'notifications': '/api/notifications/',
            'calendrier': '/api/calendrier/',
            'salons_chat': '/api/salons-chat/',
            'messages_directs': '/api/messages-directs/',
        }
    })


router = DefaultRouter()
router.register(r'projets', ProjectViewSet, basename='projet')
router.register(r'taches', TaskViewSet, basename='tache')
router.register(r'utilisateurs', UserViewSet, basename='utilisateur')
router.register(r'notifications', NotificationViewSet, basename='notification')
router.register(r'calendrier', CalendarEventViewSet, basename='calendrier')
router.register(r'salons-chat', ChatRoomViewSet, basename='salon-chat')
router.register(r'messages-directs', DirectMessageViewSet, basename='message-direct')

api_patterns = [
    path('authentification/', PublicTokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', PublicTokenRefreshView.as_view(), name='token_refresh'),
    path('inscription/', RegisterAPIView.as_view(), name='api_register'),
    path('notifications/declencer-rappels/', trigger_reminders, name='trigger_reminders'),
    path('', include(router.urls)),
]

# URL avec trailing slash pour les requêtes POST sans slash
urlpatterns_api_deprecated = [
    # Redirections pour support des anciennes URLs sans slash
]

urlpatterns = [
    path('', api_root, name='api_root'),
    path('admin/', admin.site.urls),
    path('api/', include(api_patterns)),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)