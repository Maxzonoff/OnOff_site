"""
URL-ы приложения Services.
"""

from django.urls import path
from . import views

app_name = 'services'

urlpatterns = [
    # 1. Статические пути (без параметров) — первыми
    path('', views.CategoryListView.as_view(), name='category_list'),
    path('all/', views.ServiceListView.as_view(), name='service_list'),
    path('featured/', views.FeaturedServicesView.as_view(), name='featured'),

    # 2. Пути с ОДНИМ параметром
    path('category/<slug:category_slug>/', views.ServiceListView.as_view(), name='service_by_category'),
    path('<slug:slug>/', views.CategoryDetailView.as_view(), name='category_detail'),

    # 3. Пути с ДВУМЯ параметрами — последними
    path('<slug:category_slug>/<slug:slug>/', views.ServiceDetailView.as_view(), name='service_detail'),
]