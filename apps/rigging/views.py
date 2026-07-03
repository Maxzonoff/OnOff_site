"""
Вьюшки приложения Rigging (Такелажные работы).

Отображение категорий, списка услуг и детальной страницы такелажной услуги.
"""

from django.shortcuts import get_object_or_404
from django.views.generic import ListView, DetailView
from .models import RiggingCategory, RiggingService


class RiggingCategoryListView(ListView):
    """
    Список всех категорий такелажных работ.

    Отображает активные категории с количеством услуг.
    """

    model = RiggingCategory
    template_name = 'rigging/category_list.html'
    context_object_name = 'categories'

    def get_queryset(self):
        """Возвращает только активные категории."""
        return RiggingCategory.objects.filter(is_active=True)


class RiggingCategoryDetailView(DetailView):
    """
    Детальная страница категории такелажных работ.

    Показывает описание категории и список входящих услуг.
    """

    model = RiggingCategory
    template_name = 'rigging/category_detail.html'
    context_object_name = 'category'
    slug_url_kwarg = 'slug'

    def get_context_data(self, **kwargs):
        """Добавляет список услуг категории."""
        context = super().get_context_data(**kwargs)
        context['services'] = self.object.services.filter(is_active=True)
        return context


class RiggingServiceListView(ListView):
    """
    Список всех такелажных услуг.

    С возможностью фильтрации по категории.
    """

    model = RiggingService
    template_name = 'rigging/service_list.html'
    context_object_name = 'services'
    paginate_by = 12

    def get_queryset(self):
        """Фильтрует услуги по категории если указана."""
        queryset = RiggingService.objects.filter(is_active=True)
        category_slug = self.kwargs.get('category_slug')
        if category_slug:
            queryset = queryset.filter(category__slug=category_slug)
        return queryset.select_related('category')

    def get_context_data(self, **kwargs):
        """Добавляет текущую категорию в контекст."""
        context = super().get_context_data(**kwargs)
        category_slug = self.kwargs.get('category_slug')
        if category_slug:
            context['current_category'] = RiggingCategory.objects.filter(
                slug=category_slug, is_active=True
            ).first()
        return context


class RiggingServiceDetailView(DetailView):
    """
    Детальная страница такелажной услуги.

    Показывает полное описание, галерею, прайс-лист.
    Увеличивает счетчик просмотров.
    """

    model = RiggingService
    template_name = 'rigging/service_detail.html'
    context_object_name = 'service'
    slug_url_kwarg = 'slug'

    def get_object(self, queryset=None):
        """Получает объект и увеличивает счетчик просмотров."""
        obj = super().get_object(queryset)
        obj.views_count += 1
        obj.save(update_fields=['views_count'])
        return obj

    def get_context_data(self, **kwargs):
        """Добавляет похожие услуги."""
        context = super().get_context_data(**kwargs)
        context['related_services'] = RiggingService.objects.filter(
            category=self.object.category,
            is_active=True
        ).exclude(id=self.object.id)[:4]
        return context


class FeaturedRiggingServicesView(ListView):
    """
    Популярные такелажные услуги.

    Отображает услуги, отмеченные как популярные.
    """

    model = RiggingService
    template_name = 'rigging/featured.html'
    context_object_name = 'services'

    def get_queryset(self):
        """Возвращает популярные активные услуги."""
        return RiggingService.objects.filter(is_active=True, is_featured=True)