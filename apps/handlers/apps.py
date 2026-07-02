"""
Конфигурация приложения Handlers.
"""

from django.apps import AppConfig


class HandlersConfig(AppConfig):
    """Конфигурация приложения Handlers."""

    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.handlers'
    verbose_name = 'Хэндлеры'