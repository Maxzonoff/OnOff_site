"""
Админка приложения Rigging (Такелажные работы).
"""

from django.contrib import admin
from .models import RiggingCategory, RiggingService, RiggingServiceImage, RiggingPriceTable


class RiggingServiceImageInline(admin.TabularInline):
    """Инлайн для изображений услуги."""

    model = RiggingServiceImage
    extra = 1


class RiggingPriceTableInline(admin.TabularInline):
    """Инлайн для позиций прайс-листа."""

    model = RiggingPriceTable
    extra = 1


@admin.register(RiggingCategory)
class RiggingCategoryAdmin(admin.ModelAdmin):
    """Админка категорий такелажных работ."""

    list_display = ['name', 'slug', 'order', 'is_active']
    list_editable = ['order', 'is_active']
    list_filter = ['is_active']
    search_fields = ['name', 'description']
    prepopulated_fields = {'slug': ('name',)}
    ordering = ['order', 'name']


@admin.register(RiggingService)
class RiggingServiceAdmin(admin.ModelAdmin):
    """Админка такелажных услуг."""

    list_display = ['name', 'category', 'price_from', 'is_active', 'is_featured', 'views_count']
    list_editable = ['is_active', 'is_featured']
    list_filter = ['category', 'is_active', 'is_featured']
    search_fields = ['name', 'short_description']
    prepopulated_fields = {'slug': ('name',)}
    inlines = [RiggingServiceImageInline, RiggingPriceTableInline]
    ordering = ['order', 'name']