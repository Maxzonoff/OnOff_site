"""
Контекстные процессоры приложения Core.

Добавляют общие данные в контекст всех шаблонов.
"""

from .models import SiteSettings


def site_settings(request):
    """
    Добавляет настройки сайта в контекст всех шаблонов.

    Args:
        request: HTTP запрос

    Returns:
        dict: Словарь с настройками сайта
    """
    try:
        settings = SiteSettings.objects.first()
    except SiteSettings.DoesNotExist:
        settings = None

    return {
        'site_settings': settings,
    }