"""
Админка приложения Core.
"""

from django.contrib import admin
from .models import SiteSettings, Review, Partner, Advantage, CallbackRequest


@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    """Админка для настроек сайта (Singleton)."""

    def has_add_permission(self, request):
        """Запрещает создание более одной записи."""
        return not SiteSettings.objects.exists()

    def has_delete_permission(self, request, obj=None):
        """Запрещает удаление единственной записи."""
        return False


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    """Админка для отзывов клиентов."""

    list_display = ['name', 'rating', 'service_type', 'is_published', 'created_at']
    list_filter = ['rating', 'is_published', 'created_at']
    search_fields = ['name', 'text', 'service_type']
    list_editable = ['is_published']


@admin.register(Partner)
class PartnerAdmin(admin.ModelAdmin):
    """Админка для партнеров."""

    list_display = ['name', 'website', 'is_active', 'order']
    list_editable = ['is_active', 'order']
    search_fields = ['name']


@admin.register(Advantage)
class AdvantageAdmin(admin.ModelAdmin):
    """Админка для преимуществ."""

    list_display = ['title', 'icon', 'order', 'is_active']
    list_editable = ['order', 'is_active']


@admin.register(CallbackRequest)
class CallbackRequestAdmin(admin.ModelAdmin):
    """
    Админка для заявок на обратный звонок.

    Позволяет менеджерам отслеживать и обрабатывать заявки.
    """

    list_display = [
        'name', 'phone', 'service_type', 'status', 'created_at'
    ]
    list_filter = ['status', 'created_at']
    list_editable = ['status']
    search_fields = ['name', 'phone']
    date_hierarchy = 'created_at'

    fieldsets = (
        ('Клиент', {
            'fields': ('name', 'phone', 'service_type')
        }),
        ('Детали', {
            'fields': ('comment', 'status', 'manager_comment')
        }),
    )