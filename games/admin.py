from django.contrib import admin
from .models import Publisher, Game, GameKey

# Registering the models exposes them in the administrative UI dashboard
admin.site.register(Publisher)
admin.site.register(Game)
admin.site.register(GameKey)
