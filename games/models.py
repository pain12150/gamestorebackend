from django.db import models
from django.contrib.auth.models import User


class Publisher(models.Model):
    # CharField is used for short text strings. max_length specifies the maximum characters allowed.
    name = models.CharField(max_length=200)
    
    # URLField validates that the input is a valid URL string.
    webhook_url = models.URLField()
    
    # Stores the secret token used to sign webhook requests for security.
    webhook_secret = models.CharField(max_length=64)
    
    # OneToOneField creates a 1-to-1 relationship. Each publisher has exactly one Django User profile.
    # on_delete=models.CASCADE ensures that if the Django User is deleted, the Publisher profile is deleted too.
    user = models.OneToOneField(User, on_delete=models.CASCADE)

    # The __str__ method defines the string representation of the model instance.
    # This is what appears in the Django Admin panel dropdowns and listings.
    def __str__(self):
        return self.name


class Game(models.Model):
    title = models.CharField(max_length=200)
    
    # ForeignKey creates a one-to-many relationship: a publisher can have many games, but a game belongs to one publisher.
    publisher = models.ForeignKey(Publisher, on_delete=models.CASCADE)
    
    # DecimalField is used for storing currency to prevent floating-point rounding issues.
    # max_digits=6 allows values up to 9999.99, and decimal_places=2 specifies two decimal points.
    price = models.DecimalField(max_digits=6, decimal_places=2)
    
    # Track availability status of the game product (matching frontend Game schema)
    available = models.BooleanField(default=True)

    def __str__(self):
        return self.title


class GameKey(models.Model):
    # Choices define a static list of options for the status field.
    STATUS_CHOICES = [('active', 'Active'), ('expired', 'Expired')]

    # unique=True guarantees that no two game keys can share the exact same string.
    key_string = models.CharField(max_length=50, unique=True)
    game = models.ForeignKey(Game, on_delete=models.CASCADE)
    
    # choices limits inputs to values in STATUS_CHOICES. The default is 'active'.
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='active')
    
    # DateTimeField stores date and timezone-aware time stamps.
    expires_at = models.DateTimeField()
    
    # owner is optional. Before purchase, owner is null. Thus null=True and blank=True are required.
    owner = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)

    def __str__(self):
        return self.key_string
