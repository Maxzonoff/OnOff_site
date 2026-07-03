"""
URL-ы приложения Rigging (Такелажные работы).
"""

from django.urls import path
from . import views

app_name = 'rigging'

urlpatterns = [
    # 1. Статические пути (без параметров) — первыми
    path('', views.RiggingCategoryListView.as_view(), name='category_list'),
    path('all/', views.RiggingServiceListView.as_view(), name='service_list'),
    path('featured/', views.FeaturedRiggingServicesView.as_view(), name='featured'),

    # 2. Пути с ОДНИМ параметром — НЕ конфликтующие с другими
    # Сначала путь к детальной категории (slug без префикса)
    path('<slug:slug>/', views.RiggingCategoryDetailView.as_view(), name='category_detail'),
    # Потом путь к фильтрации услуг по категории (со статическим префиксом category/)
    path('category/<slug:category_slug>/', views.RiggingServiceListView.as_view(), name='service_by_category'),

    # 3. Пути с ДВУМЯ параметрами — последними
    path('<slug:category_slug>/<slug:slug>/', views.RiggingServiceDetailView.as_view(), name='service_detail'),
]