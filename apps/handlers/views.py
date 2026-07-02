"""
Вьюшки приложения Handlers.

Отображение категорий хэндлеров и их профилей.
"""

from django.shortcuts import get_object_or_404
from django.views.generic import ListView, DetailView
from .models import HandlerCategory, HandlerProfile


class HandlerCategoryListView(ListView):
    """
    Список категорий хэндлеров.

    Показывает все активные категории с базовой информацией.
    """

    model = HandlerCategory
    template_name = 'handlers/category_list.html'
    context_object_name = 'categories'

    def get_queryset(self):
        """Возвращает активные категории."""
        return HandlerCategory.objects.filter(is_active=True)


class HandlerCategoryDetailView(DetailView):
    """
    Детальная страница категории хэндлеров.

    Показывает список доступных специалистов в категории.
    """

    model = HandlerCategory
    template_name = 'handlers/category_detail.html'
    context_object_name = 'category'
    slug_url_kwarg = 'slug'

    def get_context_data(self, **kwargs):
        """Добавляет список хэндлеров категории."""
        context = super().get_context_data(**kwargs)
        context['handlers'] = self.object.handlers.filter(
            is_available=True
        ).select_related('category')
        return context


class HandlerDetailView(DetailView):
    """
    Детальная страница хэндлера.

    Показывает профиль, отзывы и контактную информацию.
    """

    model = HandlerProfile
    template_name = 'handlers/handler_detail.html'
    context_object_name = 'handler'
    slug_url_kwarg = 'slug'

    def get_context_data(self, **kwargs):
        """Добавляет опубликованные отзывы."""
        context = super().get_context_data(**kwargs)
        context['reviews'] = self.object.reviews.filter(
            is_published=True
        )[:10]
        return context


class HandlerListView(ListView):
    """
    Список всех хэндлеров.

    С фильтрацией по категории и доступности.
    """

    model = HandlerProfile
    template_name = 'handlers/handler_list.html'
    context_object_name = 'handlers'
    paginate_by = 12

    def get_queryset(self):
        """Фильтрует хэндлеров."""
        queryset = HandlerProfile.objects.filter(is_available=True)
        category_slug = self.kwargs.get('category_slug')
        if category_slug:
            queryset = queryset.filter(category__slug=category_slug)
        return queryset.select_related('category')