from django.contrib import admin
from .models import CulturalEvent


@admin.register(CulturalEvent)
class CulturalEventAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'location', 'start_at', 'featured')
    list_filter = ('category', 'mode', 'featured')
    search_fields = ('title', 'location', 'summary')
