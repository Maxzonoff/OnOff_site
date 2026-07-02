"""
Вьюшки приложения Services.

Отображение категорий, списка услуг и детальной страницы услуги.
"""

from django.shortcuts import get_object_or_404
from django.views.generic import ListView, DetailView
from .models import ServiceCategory, Service


class CategoryListView(ListView):
    """
    Список всех категорий услуг.

    Отображает активные категории с количеством услуг.
    """

    model = ServiceCategory
    template_name = 'services/category_list.html'
    context_object_name = 'categories'

    def get_queryset(self):
        """Возвращает только активные категории."""
        return ServiceCategory.objects.filter(is_active=True)


class CategoryDetailView(DetailView):
    """
    Детальная страница категории.

    Показывает описание категории и список входящих услуг.
    """

    model = ServiceCategory
    template_name = 'services/category_detail.html'
    context_object_name = 'category'
    slug_url_kwarg = 'slug'

    def get_context_data(self, **kwargs):
        """Добавляет список услуг категории."""
        context = super().get_context_data(**kwargs)
        context['services'] = self.object.services.filter(is_active=True)
        return context


class ServiceListView(ListView):
    """
    Список всех услуг.

    С возможностью фильтрации по категории.
    """

    model = Service
    template_name = 'services/service_list.html'
    context_object_name = 'services'
    paginate_by = 12

    def get_queryset(self):
        """Фильтрует услуги по категории если указана."""
        queryset = Service.objects.filter(is_active=True)
        category_slug = self.kwargs.get('category_slug')
        if category_slug:
            queryset = queryset.filter(category__slug=category_slug)
        return queryset.select_related('category')

    def get_context_data(self, **kwargs):
        """Добавляет текущую категорию в контекст."""
        context = super().get_context_data(**kwargs)
        category_slug = self.kwargs.get('category_slug')
        if category_slug:
            context['current_category'] = get_object_or_404(
                ServiceCategory, slug=category_slug
            )
        return context


class ServiceDetailView(DetailView):
    """
    Детальная страница услуги.

    Показывает полное описание, галерею, прайс-лист.
    Увеличивает счетчик просмотров.
    """

    model = Service
    template_name = 'services/service_detail.html'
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
        context['related_services'] = Service.objects.filter(
            category=self.object.category,
            is_active=True
        ).exclude(id=self.object.id)[:4]
        return context


class FeaturedServicesView(ListView):
    """
    Популярные услуги.

    Отображает услуги, отмеченные как популярные.
    """

    model = Service
    template_name = 'services/featured.html'
    context_object_name = 'services'

    def get_queryset(self):
        """Возвращает популярные активные услуги."""
        return Service.objects.filter(is_active=True, is_featured=True)