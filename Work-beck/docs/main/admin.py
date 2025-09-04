from django.contrib import admin
from .models import Note

@admin.register(Note)
class NoteAdmin(admin.ModelAdmin):
    list_display = ['subject', 'title', 'created_at']
    list_filter = ['subject', 'created_at']
    search_fields = ['subject', 'title', 'content']