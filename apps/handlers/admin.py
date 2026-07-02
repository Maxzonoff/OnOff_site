"""
Админка приложения Handlers.
"""

from django.contrib import admin
from .models import HandlerCategory, HandlerProfile, HandlerReview


class HandlerReviewInline(admin.TabularInline):
    """Инлайн для отзывов о хэндлере."""

    model = HandlerReview
    extra = 0


@admin.register(HandlerCategory)
class HandlerCategoryAdmin(admin.ModelAdmin):
    """Админка для категорий хэндлеров."""

    list_display = ['name', 'hourly_rate_from', 'min_order_hours', 'is_active', 'order']
    list_editable = ['is_active', 'order']
    prepopulated_fields = {'slug': ('name',)}


@admin.register(HandlerProfile)
class HandlerProfileAdmin(admin.ModelAdmin):
    """Админка для профилей хэндлеров."""

    list_display = [
        'get_full_name', 'category', 'hourly_rate', 'rating',
        'is_available', 'is_verified', 'completed_orders'
    ]
    list_filter = ['category', 'is_available', 'is_verified', 'experience']
    list_editable = ['is_available', 'is_verified']
    search_fields = ['first_name', 'last_name', 'phone']
    inlines = [HandlerReviewInline]


@admin.register(HandlerReview)
class HandlerReviewAdmin(admin.ModelAdmin):
    """Админка для отзывов."""

    list_display = ['handler', 'author_name', 'rating', 'is_published', 'created_at']
    list_filter = ['rating', 'is_published', 'created_at']
    list_editable = ['is_published']