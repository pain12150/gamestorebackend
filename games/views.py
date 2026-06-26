from rest_framework import viewsets
from .models import Publisher, Game, GameKey
from .serializers import PublisherSerializer, GameSerializer, GameKeySerializer

class PublisherViewSet(viewsets.ModelViewSet):
    queryset = Publisher.objects.all()
    serializer_class = PublisherSerializer

class GameViewSet(viewsets.ModelViewSet):
    queryset = Game.objects.all()
    serializer_class = GameSerializer

class GameKeyViewSet(viewsets.ModelViewSet):
    queryset = GameKey.objects.all()
    serializer_class = GameKeySerializer
