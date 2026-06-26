from rest_framework import serializers
from .models import Publisher, Game, GameKey
from django.contrib.auth.models import User

class PublisherSerializer(serializers.ModelSerializer):
    class Meta:
        model = Publisher
        fields = '__all__'

class GameSerializer(serializers.ModelSerializer):
    # Coerce decimal to float to match the frontend TypeScript number type
    price = serializers.DecimalField(max_digits=6, decimal_places=2, coerce_to_string=False)

    class Meta:
        model = Game
        fields = ['id', 'title', 'price', 'available', 'publisher']
        extra_kwargs = {
            'publisher': {'required': False}
        }

    def create(self, validated_data):
        if 'publisher' not in validated_data:
            # Fallback to the first publisher in the database
            publisher = Publisher.objects.first()
            if not publisher:
                # Create a default user and publisher if none exist
                user, _ = User.objects.get_or_create(username='default_publisher_user')
                publisher = Publisher.objects.create(
                    name='Default Publisher',
                    webhook_url='https://example.com/webhook',
                    webhook_secret='default-secret-token-secret-token-123456789012345',
                    user=user
                )
            validated_data['publisher'] = publisher
        return super().create(validated_data)

class GameKeySerializer(serializers.ModelSerializer):
    class Meta:
        model = GameKey
        fields = '__all__'
