"""
Вьюшки приложения Core.

Главная страница и вспомогательные страницы сайта OnOff.
"""

from django.shortcuts import render, redirect
from django.contrib import messages
from django.views.decorators.http import require_POST
from django.views.generic import TemplateView, ListView
from .models import SiteSettings, Review, Advantage, CallbackRequest
from apps.services.models import ServiceCategory
from apps.handlers.models import HandlerCategory
from apps.rigging.models import RiggingCategory


class HomeView(TemplateView):
    """
    Главная страница сайта OnOff.

    Отображает основную информацию, услуги, отзывы и преимущества.
    """

    template_name = 'core/home.html'

    def get_context_data(self, **kwargs):
        """Добавляет данные для отображения на главной странице."""
        context = super().get_context_data(**kwargs)

        # Настройки сайта
        try:
            context['settings'] = SiteSettings.objects.first()
        except SiteSettings.DoesNotExist:
            context['settings'] = None

        # Категории услуг (внутренние работы)
        context['service_categories'] = ServiceCategory.objects.filter(
            is_active=True
        ).prefetch_related('services')[:6]

        # Категории такелажных работ
        context['rigging_categories'] = RiggingCategory.objects.filter(
            is_active=True
        )[:4]

        # Отзывы
        context['reviews'] = Review.objects.filter(
            is_published=True
        )[:6]

        # Преимущества (для секции, если нужно)
        context['advantages'] = Advantage.objects.filter(
            is_active=True
        )[:3]

        return context


class AboutView(TemplateView):
    """Страница 'О компании'."""

    template_name = 'core/about.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['settings'] = SiteSettings.objects.first()
        return context


class ContactsView(TemplateView):
    """Страница контактов."""

    template_name = 'core/contacts.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['settings'] = SiteSettings.objects.first()
        return context


class PrivacyView(TemplateView):
    """Страница политики конфиденциальности."""

    template_name = 'core/privacy.html'


class ReviewsListView(ListView):
    """Страница всех отзывов."""

    model = Review
    template_name = 'core/reviews.html'
    context_object_name = 'reviews'
    paginate_by = 10

    def get_queryset(self):
        """Возвращает только опубликованные отзывы."""
        return Review.objects.filter(is_published=True)


@require_POST
def callback_request(request):
    """
    Обработка заявки на обратный звонок.

    Принимает POST с именем и телефоном, сохраняет в БД
    и перенаправляет на главную с уведомлением.

    Args:
        request: HTTP POST запрос

    Returns:
        HttpResponseRedirect: Перенаправление на главную страницу
    """
    name = request.POST.get('name', '').strip()
    phone = request.POST.get('phone', '').strip()
    service_type = request.POST.get('service_type', '').strip()
    comment = request.POST.get('comment', '').strip()

    if name and phone:
        CallbackRequest.objects.create(
            name=name,
            phone=phone,
            service_type=service_type,
            comment=comment
        )
        messages.success(
            request,
            'Спасибо! Мы перезвоним вам в ближайшее время.'
        )
    else:
        messages.error(
            request,
            'Пожалуйста, заполните имя и телефон.'
        )

    return redirect('core:home')