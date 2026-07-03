"""
Модели приложения Rigging (Такелажные работы).

Описывают категории такелажных услуг и конкретные работы
для перемещения, подъема и монтажа грузов.
"""

from django.db import models
from django.urls import reverse
from django_ckeditor_5.fields import CKEditor5Field


class RiggingCategory(models.Model):
    """
    Категория такелажных работ.

    Группирует связанные услуги (переезд, подъем, монтаж и т.д.).
    """

    ICON_CHOICES = [
        ('truck', 'Переезд'),
        ('arrows-alt-v', 'Подъем'),
        ('cogs', 'Монтаж'),
        ('box', 'Упаковка'),
        ('dolly', 'Транспортировка'),
        ('warehouse', 'Складирование'),
        ('tools', 'Демонтаж'),
        ('weight-hanging', 'Крановые работы'),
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
        upload_to='rigging/categories/',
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
        verbose_name = 'Категория такелажных работ'
        verbose_name_plural = 'Категории такелажных работ'
        ordering = ['order', 'name']

    def __str__(self):
        """Возвращает название категории."""
        return self.name

    def get_absolute_url(self):
        """Возвращает URL категории."""
        return reverse('rigging:category_detail', kwargs={'slug': self.slug})


class RiggingService(models.Model):
    """
    Конкретная такелажная услуга.

    Описывает отдельную работу с ценой, характеристиками и галереей.
    """

    category = models.ForeignKey(
        RiggingCategory,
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
        help_text='Например: тонна, час, м³'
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
        upload_to='rigging/main/',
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
        verbose_name = 'Такелажная услуга'
        verbose_name_plural = 'Такелажные услуги'
        ordering = ['order', 'name']
        unique_together = ['category', 'slug']

    def __str__(self):
        """Возвращает название услуги."""
        return self.name

    def get_absolute_url(self):
        """Возвращает URL услуги."""
        return reverse('rigging:service_detail', kwargs={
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


class RiggingServiceImage(models.Model):
    """
    Изображение для галереи услуги.

    Позволяет добавлять несколько фото к одной услуге.
    """

    service = models.ForeignKey(
        RiggingService,
        on_delete=models.CASCADE,
        related_name='images',
        verbose_name='Услуга'
    )
    image = models.ImageField(
        upload_to='rigging/gallery/',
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


class RiggingPriceTable(models.Model):
    """
    Таблица цен для услуги.

    Позволяет создавать детальные прайс-листы.
    """

    service = models.ForeignKey(
        RiggingService,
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