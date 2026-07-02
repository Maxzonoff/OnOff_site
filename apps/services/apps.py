"""
Конфигурация приложения Services.
"""

from django.apps import AppConfig


class ServicesConfig(AppConfig):
    """Конфигурация приложения Services."""

    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.services'
    verbose_name = 'Услуги'