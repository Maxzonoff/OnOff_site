"""
Модели приложения Blog.

Статьи с категориями, тегами и SEO-оптимизацией.
"""

from django.db import models
from django.urls import reverse
from django.contrib.auth import get_user_model
from django_ckeditor_5.fields import CKEditor5Field

User = get_user_model()


class ArticleCategory(models.Model):
    """
    Категория статей.

    Группирует статьи по темам (сантехника, дизайн, советы).
    """

    name = models.CharField(
        max_length=100,
        verbose_name='Название'
    )
    slug = models.SlugField(
        unique=True,
        verbose_name='URL-идентификатор'
    )
    description = models.TextField(
        blank=True,
        verbose_name='Описание'
    )
    is_active = models.BooleanField(
        default=True,
        verbose_name='Активна'
    )

    class Meta:
        verbose_name = 'Категория статей'
        verbose_name_plural = 'Категории статей'

    def __str__(self):
        """Возвращает название категории."""
        return self.name


class Article(models.Model):
    """
    Статья блога.

    SEO-контент с изображениями, тегами и счетчиком просмотров.
    """

    STATUS_CHOICES = [
        ('draft', 'Черновик'),
        ('published', 'Опубликована'),
    ]

    category = models.ForeignKey(
        ArticleCategory,
        on_delete=models.SET_NULL,
        null=True,
        related_name='articles',
        verbose_name='Категория'
    )
    author = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        verbose_name='Автор'
    )
    title = models.CharField(
        max_length=200,
        verbose_name='Заголовок'
    )
    slug = models.SlugField(
        unique=True,
        verbose_name='URL-идентификатор'
    )
    excerpt = models.TextField(
        verbose_name='Краткое описание',
        help_text='Отображается в списке статей'
    )
    content = CKEditor5Field(
        verbose_name='Содержание',
        config_name='default'
    )
    image = models.ImageField(
        upload_to='blog/articles/',
        verbose_name='Изображение'
    )
    tags = models.CharField(
        max_length=500,
        blank=True,
        verbose_name='Теги',
        help_text='Через запятую'
    )
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='draft',
        verbose_name='Статус'
    )
    is_featured = models.BooleanField(
        default=False,
        verbose_name='Рекомендуемая'
    )
    views_count = models.PositiveIntegerField(
        default=0,
        verbose_name='Просмотров'
    )
    meta_title = models.CharField(
        max_length=200,
        blank=True,
        verbose_name='Meta Title'
    )
    meta_description = models.TextField(
        blank=True,
        verbose_name='Meta Description'
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Дата создания'
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name='Дата обновления'
    )
    published_at = models.DateTimeField(
        blank=True,
        null=True,
        verbose_name='Дата публикации'
    )

    class Meta:
        verbose_name = 'Статья'
        verbose_name_plural = 'Статьи'
        ordering = ['-published_at', '-created_at']

    def __str__(self):
        """Возвращает заголовок статьи."""
        return self.title

    def get_absolute_url(self):
        """Возвращает URL статьи."""
        return reverse('blog:article_detail', kwargs={'slug': self.slug})