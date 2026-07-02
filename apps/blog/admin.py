"""
Админка приложения Blog.
"""

from django.contrib import admin
from .models import ArticleCategory, Article


@admin.register(ArticleCategory)
class ArticleCategoryAdmin(admin.ModelAdmin):
    """Админка для категорий статей."""

    list_display = ['name', 'slug', 'is_active']
    list_editable = ['is_active']
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    """Админка для статей."""

    list_display = [
        'title', 'category', 'author', 'status',
        'is_featured', 'views_count', 'created_at'
    ]
    list_filter = ['status', 'is_featured', 'category', 'created_at']
    list_editable = ['status', 'is_featured']
    search_fields = ['title', 'excerpt', 'content']
    prepopulated_fields = {'slug': ('title',)}
    date_hierarchy = 'created_at'

    fieldsets = (
        ('Основное', {
            'fields': ('title', 'slug', 'category', 'author', 'status')
        }),
        ('Контент', {
            'fields': ('excerpt', 'content', 'image')
        }),
        ('SEO', {
            'fields': ('meta_title', 'meta_description', 'tags'),
            'classes': ('collapse',)
        }),
        ('Настройки', {
            'fields': ('is_featured', 'published_at')
        }),
    )
