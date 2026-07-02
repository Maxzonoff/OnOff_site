"""
Модели приложения Users.

Кастомная модель пользователя с расширенным профилем.
"""

from django.contrib.auth.models import AbstractUser
from django.db import models
from django.urls import reverse


class User(AbstractUser):
    """
    Кастомная модель пользователя Maxzonoff.

    Расширяет стандартную модель Django дополнительными полями:
    телефон, аватар, тип пользователя (клиент/подрядчик).
    """

    USER_TYPE_CHOICES = [
        ('client', 'Клиент'),
        ('contractor', 'Подрядчик'),
        ('handler', 'Хэндлер'),
    ]

    phone = models.CharField(
        max_length=20,
        blank=True,
        verbose_name='Телефон'
    )
    avatar = models.ImageField(
        upload_to='users/avatars/',
        blank=True,
        verbose_name='Аватар'
    )
    user_type = models.CharField(
        max_length=20,
        choices=USER_TYPE_CHOICES,
        default='client',
        verbose_name='Тип пользователя'
    )
    city = models.CharField(
        max_length=100,
        blank=True,
        verbose_name='Город'
    )
    address = models.CharField(
        max_length=300,
        blank=True,
        verbose_name='Адрес'
    )
    birth_date = models.DateField(
        blank=True,
        null=True,
        verbose_name='Дата рождения'
    )
    email_verified = models.BooleanField(
        default=False,
        verbose_name='Email подтвержден'
    )
    phone_verified = models.BooleanField(
        default=False,
        verbose_name='Телефон подтвержден'
    )
    notification_email = models.BooleanField(
        default=True,
        verbose_name='Уведомления на email'
    )
    notification_sms = models.BooleanField(
        default=False,
        verbose_name='Уведомления по SMS'
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Дата регистрации'
    )

    class Meta:
        verbose_name = 'Пользователь'
        verbose_name_plural = 'Пользователи'

    def __str__(self):
        """Возвращает имя пользователя или username."""
        return self.get_full_name() or self.username

    def get_absolute_url(self):
        """Возвращает URL профиля."""
        return reverse('users:profile')

    def get_avatar_url(self):
        """
        Возвращает URL аватара или заглушку.

        Returns:
            str: URL изображения аватара
        """
        if self.avatar:
            return self.avatar.url
        return '/static/images/default-avatar.png'