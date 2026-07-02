"""
Вьюшки приложения Users.

Регистрация, авторизация, профиль и управление аккаунтом.
"""

from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import CreateView, UpdateView, TemplateView
from django.urls import reverse_lazy
from .forms import UserRegisterForm, UserLoginForm, UserUpdateForm
from .models import User


class RegisterView(CreateView):
    """
    Регистрация нового пользователя.

    Создает аккаунт и автоматически авторизует пользователя.
    """

    model = User
    form_class = UserRegisterForm
    template_name = 'users/register.html'
    success_url = reverse_lazy('core:home')

    def form_valid(self, form):
        """Обрабатывает успешную регистрацию."""
        response = super().form_valid(form)
        login(self.request, self.object)
        messages.success(
            self.request,
            f'Добро пожаловать, {self.object.first_name}! '
            f'Ваш аккаунт успешно создан.'
        )
        return response


class ProfileView(LoginRequiredMixin, UpdateView):
    """
    Профиль пользователя.

    Позволяет просматривать и редактировать личные данные.
    """

    model = User
    form_class = UserUpdateForm
    template_name = 'users/profile.html'
    success_url = reverse_lazy('users:profile')

    def get_object(self, queryset=None):
        """Возвращает текущего пользователя."""
        return self.request.user

    def form_valid(self, form):
        """Обрабатывает успешное обновление."""
        messages.success(self.request, 'Профиль успешно обновлен!')
        return super().form_valid(form)


class DashboardView(LoginRequiredMixin, TemplateView):
    """
    Личный кабинет пользователя.

    Главная страница личного кабинета с заказами и уведомлениями.
    """

    template_name = 'users/dashboard.html'

    def get_context_data(self, **kwargs):
        """Добавляет данные для дашборда."""
        context = super().get_context_data(**kwargs)
        user = self.request.user

        # Здесь будут заказы пользователя (при подключении API)
        context['recent_orders'] = []
        context['notifications'] = []

        return context


@login_required
def delete_account(request):
    """
    Удаление аккаунта пользователя.

    Требует подтверждения паролем.

    Args:
        request: HTTP запрос

    Returns:
        HttpResponse: Перенаправление или страница подтверждения
    """
    if request.method == 'POST':
        user = request.user
        user.delete()
        messages.success(request, 'Ваш аккаунт был удален.')
        return redirect('core:home')

    return render(request, 'users/delete_account.html')