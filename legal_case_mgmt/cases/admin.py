from django.contrib import admin
from .models import Case, CaseNote


@admin.register(Case)
class CaseAdmin(admin.ModelAdmin):
    list_display = ['case_number', 'title', 'case_type', 'status', 'priority', 'assigned_lawyer', 'created_at']
    list_filter = ['status', 'case_type', 'priority']
    search_fields = ['case_number', 'title', 'court_name']
    filter_horizontal = ['team_members']


@admin.register(CaseNote)
class CaseNoteAdmin(admin.ModelAdmin):
    list_display = ['case', 'author', 'is_private', 'created_at']
