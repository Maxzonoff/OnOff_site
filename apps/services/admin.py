"""
Админка приложения Services.
"""

from django.contrib import admin
from .models import ServiceCategory, Service, ServiceImage, PriceTable


class ServiceImageInline(admin.TabularInline):
    """Инлайн для изображений услуги."""

    model = ServiceImage
    extra = 1


class PriceTableInline(admin.TabularInline):
    """Инлайн для прайс-листа."""

    model = PriceTable
    extra = 3


@admin.register(ServiceCategory)
class ServiceCategoryAdmin(admin.ModelAdmin):
    """Админка для категорий услуг."""

    list_display = ['name', 'icon', 'order', 'is_active']
    list_editable = ['order', 'is_active']
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ['name']


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    """Админка для услуг."""

    list_display = [
        'name', 'category', 'price_from', 'is_active',
        'is_featured', 'views_count', 'created_at'
    ]
    list_filter = ['category', 'is_active', 'is_featured', 'created_at']
    list_editable = ['is_active', 'is_featured']
    search_fields = ['name', 'short_description']
    prepopulated_fields = {'slug': ('name',)}
    inlines = [ServiceImageInline, PriceTableInline]
    date_hierarchy = 'created_at'