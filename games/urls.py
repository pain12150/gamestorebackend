from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import PublisherViewSet, GameViewSet, GameKeyViewSet

router = DefaultRouter()
router.register(r'publishers', PublisherViewSet, basename='publisher')
router.register(r'games', GameViewSet, basename='game')
router.register(r'gamekeys', GameKeyViewSet, basename='gamekey')

urlpatterns = [
    path('', include(router.urls)),
]
