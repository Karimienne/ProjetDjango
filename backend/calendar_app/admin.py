from django.contrib import admin
from .models import CalendarEvent


@admin.register(CalendarEvent)
class CalendarEventAdmin(admin.ModelAdmin):
    list_display = ['title', 'event_type', 'user', 'start_datetime', 'task', 'project']
    list_filter = ['event_type', 'user', 'created_at']
    search_fields = ['title', 'description']
    date_hierarchy = 'start_datetime'

