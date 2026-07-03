"""
Админка приложения Core.
"""

from django.contrib import admin
from .models import SiteSettings, Review, Partner, Advantage, CallbackRequest, FooterLink


@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    """Админка настроек сайта."""

    fieldsets = [
        ('Основное', {
            'fields': ['site_name', 'slogan', 'logo', 'favicon']
        }),
        ('Контакты', {
            'fields': ['phone', 'phone_second', 'email', 'address', 'working_hours']
        }),
        ('SEO', {
            'fields': ['meta_description', 'meta_keywords']
        }),
        ('Социальные сети', {
            'fields': ['vk', 'telegram', 'whatsapp']
        }),
        ('Счетчики', {
            'fields': ['completed_projects', 'happy_clients', 'years_experience', 'team_members']
        }),
        ('Футер', {
            'fields': ['footer_text', 'footer_copyright']
        }),
    ]


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    """Админка отзывов."""

    list_display = ['name', 'rating', 'service_type', 'is_published', 'created_at']
    list_editable = ['is_published']
    list_filter = ['is_published', 'rating', 'created_at']
    search_fields = ['name', 'text', 'service_type']


@admin.register(Partner)
class PartnerAdmin(admin.ModelAdmin):
    """Админка партнеров."""

    list_display = ['name', 'website', 'is_active', 'order']
    list_editable = ['is_active', 'order']
    list_filter = ['is_active']


@admin.register(Advantage)
class AdvantageAdmin(admin.ModelAdmin):
    """Админка преимуществ."""

    list_display = ['title', 'icon', 'order', 'is_active']
    list_editable = ['order', 'is_active']
    list_filter = ['is_active']


@admin.register(CallbackRequest)
class CallbackRequestAdmin(admin.ModelAdmin):
    """Админка заявок на звонок."""

    list_display = ['name', 'phone', 'service_type', 'status', 'created_at']
    list_editable = ['status']
    list_filter = ['status', 'created_at']
    search_fields = ['name', 'phone']
    readonly_fields = ['created_at']


@admin.register(FooterLink)
class FooterLinkAdmin(admin.ModelAdmin):
    """Админка ссылок в футере."""

    list_display = ['title', 'link_type', 'url', 'order', 'is_active']
    list_editable = ['order', 'is_active']
    list_filter = ['link_type', 'is_active']
    search_fields = ['title', 'url']