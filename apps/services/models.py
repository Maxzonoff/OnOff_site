"""
Модели приложения Services.

Описывают структуру категорий услуг и конкретных услуг
для внутренних строительных работ.
"""

from django.db import models
from django.urls import reverse
from django_ckeditor_5.fields import CKEditor5Field


class ServiceCategory(models.Model):
    """
    Категория услуг.

    Группирует связанные услуги (сантехника, электрика и т.д.).
    """

    ICON_CHOICES = [
        ('droplet', 'Сантехника'),
        ('bolt', 'Электрика'),
        ('layer-group', 'Потолки'),
        ('square', 'Полы'),
        ('paint-roller', 'Покраска'),
        ('hammer', 'Отделка'),
        ('ruler-combined', 'Плитка'),
        ('door-open', 'Двери'),
        ('window-maximize', 'Окна'),
        ('fire', 'Отопление'),
    ]

    name = models.CharField(
        max_length=100,
        verbose_name='Название категории'
    )
    slug = models.SlugField(
        unique=True,
        verbose_name='URL-идентификатор'
    )
    icon = models.CharField(
        max_length=20,
        choices=ICON_CHOICES,
        verbose_name='Иконка'
    )
    description = models.TextField(
        verbose_name='Краткое описание'
    )
    full_description = CKEditor5Field(
        verbose_name='Полное описание',
        blank=True
    )
    image = models.ImageField(
        upload_to='services/categories/',
        blank=True,
        verbose_name='Изображение категории'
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
    is_active = models.BooleanField(
        default=True,
        verbose_name='Активна'
    )
    order = models.PositiveSmallIntegerField(
        default=0,
        verbose_name='Порядок отображения'
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Дата создания'
    )

    class Meta:
        verbose_name = 'Категория услуг'
        verbose_name_plural = 'Категории услуг'
        ordering = ['order', 'name']

    def __str__(self):
        """Возвращает название категории."""
        return self.name

    def get_absolute_url(self):
        """Возвращает URL категории."""
        return reverse('services:category_detail', kwargs={'slug': self.slug})


class Service(models.Model):
    """
    Конкретная услуга.

    Описывает отдельную услугу с ценой, характеристиками и галереей.
    """

    category = models.ForeignKey(
        ServiceCategory,
        on_delete=models.CASCADE,
        related_name='services',
        verbose_name='Категория'
    )
    name = models.CharField(
        max_length=200,
        verbose_name='Название услуги'
    )
    slug = models.SlugField(
        verbose_name='URL-идентификатор'
    )
    short_description = models.TextField(
        verbose_name='Краткое описание'
    )
    full_description = CKEditor5Field(
        verbose_name='Полное описание',
        blank=True
    )
    price_from = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name='Цена от (руб.)'
    )
    price_to = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        blank=True,
        null=True,
        verbose_name='Цена до (руб.)'
    )
    price_per_unit = models.CharField(
        max_length=50,
        blank=True,
        verbose_name='Единица измерения',
        help_text='Например: м², пог. м, точка'
    )
    duration = models.CharField(
        max_length=100,
        blank=True,
        verbose_name='Срок выполнения'
    )
    warranty = models.CharField(
        max_length=100,
        default='1 год',
        verbose_name='Гарантия'
    )
    main_image = models.ImageField(
        upload_to='services/main/',
        blank=True,
        verbose_name='Главное изображение'
    )
    is_active = models.BooleanField(
        default=True,
        verbose_name='Активна'
    )
    is_featured = models.BooleanField(
        default=False,
        verbose_name='Популярная услуга'
    )
    order = models.PositiveSmallIntegerField(
        default=0,
        verbose_name='Порядок'
    )
    views_count = models.PositiveIntegerField(
        default=0,
        verbose_name='Просмотров'
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Дата создания'
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name='Дата обновления'
    )

    class Meta:
        verbose_name = 'Услуга'
        verbose_name_plural = 'Услуги'
        ordering = ['order', 'name']
        unique_together = ['category', 'slug']

    def __str__(self):
        """Возвращает название услуги."""
        return self.name

    def get_absolute_url(self):
        """Возвращает URL услуги."""
        return reverse('services:service_detail', kwargs={
            'category_slug': self.category.slug,
            'slug': self.slug
        })

    def get_price_display(self):
        """
        Форматирует отображение цены.

        Returns:
            str: Строка с ценой или диапазоном цен
        """
        if self.price_to:
            return f'от {self.price_from:,.0f} до {self.price_to:,.0f} ₽'
        return f'от {self.price_from:,.0f} ₽'


class ServiceImage(models.Model):
    """
    Изображение для галереи услуги.

    Позволяет добавлять несколько фото к одной услуге.
    """

    service = models.ForeignKey(
        Service,
        on_delete=models.CASCADE,
        related_name='images',
        verbose_name='Услуга'
    )
    image = models.ImageField(
        upload_to='services/gallery/',
        verbose_name='Изображение'
    )
    caption = models.CharField(
        max_length=200,
        blank=True,
        verbose_name='Подпись'
    )
    order = models.PositiveSmallIntegerField(
        default=0,
        verbose_name='Порядок'
    )

    class Meta:
        verbose_name = 'Изображение услуги'
        verbose_name_plural = 'Изображения услуг'
        ordering = ['order']

    def __str__(self):
        """Возвращает подпись или название услуги."""
        return self.caption or f'Фото {self.service.name}'


class PriceTable(models.Model):
    """
    Таблица цен для услуги.

    Позволяет создавать детальные прайс-листы.
    """

    service = models.ForeignKey(
        Service,
        on_delete=models.CASCADE,
        related_name='prices',
        verbose_name='Услуга'
    )
    work_name = models.CharField(
        max_length=200,
        verbose_name='Наименование работы'
    )
    unit = models.CharField(
        max_length=50,
        verbose_name='Единица измерения'
    )
    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name='Цена'
    )
    order = models.PositiveSmallIntegerField(
        default=0,
        verbose_name='Порядок'
    )

    class Meta:
        verbose_name = 'Позиция прайса'
        verbose_name_plural = 'Прайс-лист'
        ordering = ['order']

    def __str__(self):
        """Возвращает наименование работы."""
        return self.work_name