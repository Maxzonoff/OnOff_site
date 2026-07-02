"""
URL-ы приложения Handlers.
"""

from django.urls import path
from . import views

app_name = 'handlers'

urlpatterns = [
    # Статические пути первыми
    path('', views.HandlerCategoryListView.as_view(), name='category_list'),
    path('all/', views.HandlerListView.as_view(), name='handler_list'),

    # Пути с одним параметром
    path('category/<slug:category_slug>/', views.HandlerListView.as_view(), name='handler_by_category'),
    path('<slug:slug>/', views.HandlerCategoryDetailView.as_view(), name='category_detail'),

    # Пути с двумя параметрами — последними
    path('profile/<int:pk>/', views.HandlerDetailView.as_view(), name='handler_detail'),
]
