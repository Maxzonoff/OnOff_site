"""
Модели приложения Handlers.

Описывают категории хэндлеров и их профили с рейтингом и отзывами.
"""

from django.db import models
from django.urls import reverse
from django.core.validators import MinValueValidator, MaxValueValidator


class HandlerCategory(models.Model):
    """
    Категория хэндлеров.

    Группирует специалистов по типу работ (муж на час, грузчики).
    """

    ICON_CHOICES = [
        ('user-cog', 'Муж на час'),
        ('dolly', 'Грузчики'),
        ('hands-helping', 'Помощники'),
        ('hard-hat', 'Разнорабочие'),
        ('broom', 'Уборка'),
        ('truck-moving', 'Переезды'),
        ('tools', 'Мелкий ремонт'),
        ('paint-roller', 'Подсобные работы'),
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
        verbose_name='Описание'
    )
    hourly_rate_from = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        verbose_name='Ставка от (руб/час)'
    )
    hourly_rate_to = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        blank=True,
        null=True,
        verbose_name='Ставка до (руб/час)'
    )
    min_order_hours = models.PositiveSmallIntegerField(
        default=2,
        verbose_name='Минимальный заказ (часов)'
    )
    image = models.ImageField(
        upload_to='handlers/categories/',
        blank=True,
        verbose_name='Изображение'
    )
    is_active = models.BooleanField(
        default=True,
        verbose_name='Активна'
    )
    order = models.PositiveSmallIntegerField(
        default=0,
        verbose_name='Порядок'
    )

    class Meta:
        verbose_name = 'Категория хэндлеров'
        verbose_name_plural = 'Категории хэндлеров'
        ordering = ['order', 'name']

    def __str__(self):
        """Возвращает название категории."""
        return self.name

    def get_absolute_url(self):
        """Возвращает URL категории."""
        return reverse('handlers:category_detail', kwargs={'slug': self.slug})


class HandlerProfile(models.Model):
    """
    Профиль хэндлера.

    Содержит информацию о специалисте, его навыки и рейтинг.
    """

    EXPERIENCE_CHOICES = [
        (1, 'До 1 года'),
        (2, '1-3 года'),
        (3, '3-5 лет'),
        (4, '5-10 лет'),
        (5, 'Более 10 лет'),
    ]

    category = models.ForeignKey(
        HandlerCategory,
        on_delete=models.CASCADE,
        related_name='handlers',
        verbose_name='Категория'
    )
    first_name = models.CharField(
        max_length=50,
        verbose_name='Имя'
    )
    last_name = models.CharField(
        max_length=50,
        verbose_name='Фамилия'
    )
    photo = models.ImageField(
        upload_to='handlers/photos/',
        blank=True,
        verbose_name='Фото'
    )
    phone = models.CharField(
        max_length=20,
        verbose_name='Телефон'
    )
    email = models.EmailField(
        blank=True,
        verbose_name='Email'
    )
    experience = models.PositiveSmallIntegerField(
        choices=EXPERIENCE_CHOICES,
        verbose_name='Опыт работы'
    )
    bio = models.TextField(
        verbose_name='О себе'
    )
    skills = models.CharField(
        max_length=500,
        verbose_name='Навыки',
        help_text='Перечислите через запятую'
    )
    hourly_rate = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        verbose_name='Почасовая ставка (руб.)'
    )
    is_available = models.BooleanField(
        default=True,
        verbose_name='Доступен для заказов'
    )
    is_verified = models.BooleanField(
        default=False,
        verbose_name='Проверенный специалист'
    )
    rating = models.DecimalField(
        max_digits=2,
        decimal_places=1,
        default=5.0,
        validators=[MinValueValidator(1.0), MaxValueValidator(5.0)],
        verbose_name='Рейтинг'
    )
    reviews_count = models.PositiveIntegerField(
        default=0,
        verbose_name='Количество отзывов'
    )
    completed_orders = models.PositiveIntegerField(
        default=0,
        verbose_name='Выполнено заказов'
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Дата регистрации'
    )

    class Meta:
        verbose_name = 'Хэндлер'
        verbose_name_plural = 'Хэндлеры'
        ordering = ['-rating', '-completed_orders']

    def __str__(self):
        """Возвращает полное имя хэндлера."""
        return f'{self.first_name} {self.last_name}'

    def get_full_name(self):
        """Возвращает полное имя."""
        return f'{self.first_name} {self.last_name}'

    def get_initials(self):
        """Возвращает инициалы."""
        return f'{self.first_name[0]}.{self.last_name[0]}.'


class HandlerReview(models.Model):
    """
    Отзыв о хэндлере.

    Клиенты оставляют отзывы после выполнения работы.
    """

    handler = models.ForeignKey(
        HandlerProfile,
        on_delete=models.CASCADE,
        related_name='reviews',
        verbose_name='Хэндлер'
    )
    author_name = models.CharField(
        max_length=100,
        verbose_name='Имя автора'
    )
    text = models.TextField(
        verbose_name='Текст отзыва'
    )
    rating = models.PositiveSmallIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)],
        verbose_name='Оценка'
    )
    is_published = models.BooleanField(
        default=False,
        verbose_name='Опубликован'
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Дата создания'
    )

    class Meta:
        verbose_name = 'Отзыв о хэндлере'
        verbose_name_plural = 'Отзывы о хэндлерах'
        ordering = ['-created_at']

    def __str__(self):
        """Возвращает автора и оценку."""
        return f'{self.author_name} - {self.rating}⭐'