"""Администрирование моделей."""
from django.contrib import admin

from .models import Task


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    """Настройка отображения задач в админке."""

    list_display = ('title', 'description', 'completed')


admin.site.register(Task, TaskAdmin)
