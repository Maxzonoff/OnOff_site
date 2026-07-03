"""
Sitemap для SEO.

Генерирует XML карту сайта для поисковых систем.
"""

from django.contrib.sitemaps import Sitemap
from django.urls import reverse
from apps.services.models import Service
from apps.rigging.models import RiggingService


class StaticViewSitemap(Sitemap):
    """Sitemap для статических страниц."""

    priority = 0.5
    changefreq = 'daily'

    def items(self):
        """Возвращает список имен URL-ов."""
        return ['core:home', 'core:about', 'core:contacts', 'core:reviews']

    def location(self, item):
        """Возвращает URL для элемента."""
        return reverse(item)


class ServiceSitemap(Sitemap):
    """Sitemap для услуг."""

    changefreq = 'weekly'
    priority = 0.8

    def items(self):
        """Возвращает все активные услуги."""
        return Service.objects.filter(is_active=True)

    def lastmod(self, obj):
        """Возвращает дату последнего изменения."""
        return obj.updated_at


class RiggingSitemap(Sitemap):
    """Sitemap для такелажных услуг."""

    changefreq = 'weekly'
    priority = 0.8

    def items(self):
        """Возвращает все активные такелажные услуги."""
        return RiggingService.objects.filter(is_active=True)

    def lastmod(self, obj):
        """Возвращает дату последнего изменения."""
        return obj.updated_at