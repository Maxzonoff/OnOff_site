"""
Конфигурация приложения Rigging (Такелажные работы).
"""

from django.apps import AppConfig


class RiggingConfig(AppConfig):
    """
    Конфигурация приложения такелажных работ OnOff.
    """

    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.rigging'
    verbose_name = 'Такелажные работы'

    def ready(self):
        """Вызывается при готовности приложения."""
        pass