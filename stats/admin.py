from django.contrib import admin
from .models import Feature, Interaction

# Register Feature model
@admin.register(Feature)
class FeatureAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)

# Register Interaction model
@admin.register(Interaction)
class InteractionAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'feature', 'timestamp')
    list_filter = ('feature', 'timestamp')
    search_fields = ('user__username', 'feature__name', 'feedback')
