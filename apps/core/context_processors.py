"""
Контекстные процессоры приложения Core.

Добавляют общие данные в контекст всех шаблонов.
"""

from .models import SiteSettings, FooterLink


def site_settings(request):
    """
    Добавляет настройки сайта и ссылки футера в контекст всех шаблонов.

    Args:
        request: HTTP запрос

    Returns:
        dict: Словарь с настройками сайта и ссылками футера
    """
    try:
        settings = SiteSettings.objects.first()
    except SiteSettings.DoesNotExist:
        settings = None

    footer_links = FooterLink.objects.filter(is_active=True).order_by('order')

    return {
        'site_settings': settings,
        'footer_links': footer_links,
    }