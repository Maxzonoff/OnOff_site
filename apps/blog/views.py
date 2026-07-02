"""
Вьюшки приложения Blog.

Отображение статей, категорий и поиска по блогу.
"""

from django.shortcuts import get_object_or_404
from django.views.generic import ListView, DetailView
from django.db.models import Q
from .models import Article, ArticleCategory


class ArticleListView(ListView):
    """
    Список всех опубликованных статей.

    С пагинацией и фильтрацией по категории.
    """

    model = Article
    template_name = 'blog/article_list.html'
    context_object_name = 'articles'
    paginate_by = 9

    def get_queryset(self):
        """Возвращает опубликованные статьи."""
        queryset = Article.objects.filter(status='published')

        # Фильтрация по категории
        category_slug = self.kwargs.get('category_slug')
        if category_slug:
            queryset = queryset.filter(category__slug=category_slug)

        # Поиск
        search_query = self.request.GET.get('q')
        if search_query:
            queryset = queryset.filter(
                Q(title__icontains=search_query) |
                Q(excerpt__icontains=search_query) |
                Q(content__icontains=search_query)
            )

        return queryset.select_related('category', 'author')

    def get_context_data(self, **kwargs):
        """Добавляет категории и поисковый запрос."""
        context = super().get_context_data(**kwargs)
        context['categories'] = ArticleCategory.objects.filter(is_active=True)
        context['featured_articles'] = Article.objects.filter(
            status='published', is_featured=True
        )[:3]
        context['search_query'] = self.request.GET.get('q', '')

        category_slug = self.kwargs.get('category_slug')
        if category_slug:
            context['current_category'] = get_object_or_404(
                ArticleCategory, slug=category_slug
            )

        return context


class ArticleDetailView(DetailView):
    """
    Детальная страница статьи.

    Показывает полный текст, автора, похожие статьи.
    Увеличивает счетчик просмотров.
    """

    model = Article
    template_name = 'blog/article_detail.html'
    context_object_name = 'article'
    slug_url_kwarg = 'slug'
    queryset = Article.objects.filter(status='published')

    def get_object(self, queryset=None):
        """Получает объект и увеличивает просмотры."""
        obj = super().get_object(queryset)
        obj.views_count += 1
        obj.save(update_fields=['views_count'])
        return obj

    def get_context_data(self, **kwargs):
        """Добавляет похожие статьи."""
        context = super().get_context_data(**kwargs)

        # Похожие статьи из той же категории
        context['related_articles'] = Article.objects.filter(
            category=self.object.category,
            status='published'
        ).exclude(id=self.object.id)[:3]

        return context