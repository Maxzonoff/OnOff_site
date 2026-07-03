"""
Модели приложения Core.

Содержит модели для настроек сайта, отзывов клиентов, партнеров и блоков футера.
"""

from django.db import models


class SiteSettings(models.Model):
    """
    Настройки сайта OnOff.

    Хранит контактную информацию, SEO-данные и настройки отображения.
    Только одна запись должна существовать (Singleton).
    """

    site_name = models.CharField(
        max_length=100,
        default='OnOff',
        verbose_name='Название сайта'
    )
    slogan = models.CharField(
        max_length=200,
        default='Профессиональные строительные услуги',
        verbose_name='Слоган'
    )
    phone = models.CharField(
        max_length=20,
        verbose_name='Телефон'
    )
    phone_second = models.CharField(
        max_length=20,
        blank=True,
        verbose_name='Дополнительный телефон'
    )
    email = models.EmailField(
        verbose_name='Email'
    )
    address = models.CharField(
        max_length=300,
        verbose_name='Адрес'
    )
    working_hours = models.CharField(
        max_length=200,
        default='Пн-Пт: 8:00 - 20:00, Сб-Вс: 9:00 - 18:00',
        verbose_name='Часы работы'
    )
    meta_description = models.TextField(
        verbose_name='Meta Description',
        help_text='Описание для поисковых систем'
    )
    meta_keywords = models.CharField(
        max_length=500,
        verbose_name='Meta Keywords',
        help_text='Ключевые слова через запятую'
    )
    logo = models.ImageField(
        upload_to='core/logo/',
        blank=True,
        verbose_name='Логотип'
    )
    favicon = models.ImageField(
        upload_to='core/favicon/',
        blank=True,
        verbose_name='Favicon'
    )

    # Социальные сети
    vk = models.URLField(blank=True, verbose_name='ВКонтакте')
    telegram = models.URLField(blank=True, verbose_name='Telegram')
    whatsapp = models.URLField(blank=True, verbose_name='WhatsApp')

    # Счетчики для главной страницы
    completed_projects = models.PositiveIntegerField(
        default=0,
        verbose_name='Выполненных проектов'
    )
    happy_clients = models.PositiveIntegerField(
        default=0,
        verbose_name='Довольных клиентов'
    )
    years_experience = models.PositiveIntegerField(
        default=0,
        verbose_name='Лет опыта'
    )
    team_members = models.PositiveIntegerField(
        default=0,
        verbose_name='Специалистов в команде'
    )

    # Текст футера
    footer_text = models.TextField(
        blank=True,
        default='Профессиональные строительные услуги и грамотные специалисты для вашего дома и бизнеса.',
        verbose_name='Текст в футере'
    )
    footer_copyright = models.CharField(
        max_length=200,
        blank=True,
        default='OnOff. Все права защищены.',
        verbose_name='Текст копирайта'
    )

    class Meta:
        verbose_name = 'Настройки сайта'
        verbose_name_plural = 'Настройки сайта'

    def __str__(self):
        """Возвращает название сайта."""
        return self.site_name

    def save(self, *args, **kwargs):
        """Переопределение save для обеспечения Singleton."""
        if not self.pk and SiteSettings.objects.exists():
            raise ValueError('Может существовать только одна запись настроек')
        super().save(*args, **kwargs)


class Review(models.Model):
    """
    Отзыв клиента.

    Модель для хранения отзывов с рейтингом и фото клиента.
    """

    RATING_CHOICES = [
        (1, '⭐'),
        (2, '⭐⭐'),
        (3, '⭐⭐⭐'),
        (4, '⭐⭐⭐⭐'),
        (5, '⭐⭐⭐⭐⭐'),
    ]

    name = models.CharField(
        max_length=100,
        verbose_name='Имя клиента'
    )
    photo = models.ImageField(
        upload_to='core/reviews/',
        blank=True,
        verbose_name='Фото клиента'
    )
    text = models.TextField(
        verbose_name='Текст отзыва'
    )
    rating = models.PositiveSmallIntegerField(
        choices=RATING_CHOICES,
        default=5,
        verbose_name='Рейтинг'
    )
    service_type = models.CharField(
        max_length=100,
        verbose_name='Тип услуги',
        help_text='Например: Ремонт ванной, Электрика'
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
        verbose_name = 'Отзыв'
        verbose_name_plural = 'Отзывы'
        ordering = ['-created_at']

    def __str__(self):
        """Возвращает имя клиента и рейтинг."""
        return f'{self.name} - {self.get_rating_display()}'


class Partner(models.Model):
    """
    Партнер или поставщик.

    Отображается в разделе "Наши партнеры" на главной странице.
    """

    name = models.CharField(
        max_length=100,
        verbose_name='Название'
    )
    logo = models.ImageField(
        upload_to='core/partners/',
        blank=True,
        verbose_name='Логотип'
    )
    website = models.URLField(
        blank=True,
        verbose_name='Сайт'
    )
    description = models.TextField(
        blank=True,
        verbose_name='Описание'
    )
    is_active = models.BooleanField(
        default=True,
        verbose_name='Активен'
    )
    order = models.PositiveSmallIntegerField(
        default=0,
        verbose_name='Порядок отображения'
    )

    class Meta:
        verbose_name = 'Партнер'
        verbose_name_plural = 'Партнеры'
        ordering = ['order']

    def __str__(self):
        """Возвращает название партнера."""
        return self.name


class Advantage(models.Model):
    """
    Преимущество компании.

    Отображается на главной странице с иконкой и описанием.
    """

    ICON_CHOICES = [
        ('shield', 'Гарантия'),
        ('clock', 'Скорость'),
        ('tools', 'Профессионализм'),
        ('wallet', 'Цена'),
        ('star', 'Качество'),
        ('headset', 'Поддержка'),
    ]

    title = models.CharField(
        max_length=100,
        verbose_name='Заголовок'
    )
    icon = models.CharField(
        max_length=20,
        choices=ICON_CHOICES,
        verbose_name='Иконка'
    )
    description = models.TextField(
        verbose_name='Описание'
    )
    order = models.PositiveSmallIntegerField(
        default=0,
        verbose_name='Порядок'
    )
    is_active = models.BooleanField(
        default=True,
        verbose_name='Активно'
    )

    class Meta:
        verbose_name = 'Преимущество'
        verbose_name_plural = 'Преимущества'
        ordering = ['order']

    def __str__(self):
        """Возвращает заголовок преимущества."""
        return self.title


class CallbackRequest(models.Model):
    """
    Заявка на обратный звонок.

    Клиент оставляет номер — менеджер перезванивает.
    Хранит контактные данные и статус обработки.
    """

    STATUS_CHOICES = [
        ('new', 'Новая'),
        ('processing', 'В обработке'),
        ('completed', 'Обработана'),
        ('cancelled', 'Отменена'),
    ]

    name = models.CharField(
        max_length=100,
        verbose_name='Имя'
    )
    phone = models.CharField(
        max_length=20,
        verbose_name='Телефон'
    )
    service_type = models.CharField(
        max_length=100,
        blank=True,
        verbose_name='Тип услуги'
    )
    comment = models.TextField(
        blank=True,
        verbose_name='Комментарий'
    )
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='new',
        verbose_name='Статус'
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Дата'
    )
    manager_comment = models.TextField(
        blank=True,
        verbose_name='Комментарий менеджера'
    )

    class Meta:
        verbose_name = 'Заявка на звонок'
        verbose_name_plural = 'Заявки на звонок'
        ordering = ['-created_at']

    def __str__(self):
        """Возвращает имя и телефон клиента."""
        return f'Заявка от {self.name} ({self.phone})'


class FooterLink(models.Model):
    """
    Ссылка в футере.

    Управляется из админки, отображается в футере сайта.
    """

    LINK_TYPE_CHOICES = [
        ('service', 'Услуга'),
        ('rigging', 'Такелаж'),
        ('handler', 'Хэндлер'),
        ('page', 'Страница'),
        ('external', 'Внешняя ссылка'),
    ]

    title = models.CharField(
        max_length=100,
        verbose_name='Название ссылки'
    )
    url = models.CharField(
        max_length=500,
        verbose_name='URL',
        help_text='URL или имя URL-шаблона Django (например: core:contacts)'
    )
    link_type = models.CharField(
        max_length=20,
        choices=LINK_TYPE_CHOICES,
        default='page',
        verbose_name='Тип ссылки'
    )
    order = models.PositiveSmallIntegerField(
        default=0,
        verbose_name='Порядок'
    )
    is_active = models.BooleanField(
        default=True,
        verbose_name='Активна'
    )

    class Meta:
        verbose_name = 'Ссылка в футере'
        verbose_name_plural = 'Ссылки в футере'
        ordering = ['order']

    def __str__(self):
        """Возвращает название ссылки."""
        return self.title