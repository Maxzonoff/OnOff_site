"""
URL конфигурация проекта OnOff.

Основной маршрутизатор проекта, включающий URL-ы всех приложений.
"""

from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.sitemaps.views import sitemap
from apps.core.sitemaps import StaticViewSitemap, ServiceSitemap, RiggingSitemap

# Карта сайта для SEO
sitemaps = {
    'static': StaticViewSitemap,
    'services': ServiceSitemap,
    'rigging': RiggingSitemap,
}

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('apps.core.urls', namespace='core')),
    path('services/', include('apps.services.urls', namespace='services')),
    path('handlers/', include('apps.handlers.urls', namespace='handlers')),
    path('rigging/', include('apps.rigging.urls', namespace='rigging')),
    path('users/', include('apps.users.urls', namespace='users')),
    path('blog/', include('apps.blog.urls', namespace='blog')),
    path('sitemap.xml', sitemap, {'sitemaps': sitemaps}, name='django.contrib.sitemaps.views.sitemap'),
    path('robots.txt', include('robots.urls')),
    path('ckeditor5/', include('django_ckeditor_5.urls')),
]

# Статические и медиа файлы в режиме отладки
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)