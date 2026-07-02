"""
URL-ы приложения Core.
"""

from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    path('', views.HomeView.as_view(), name='home'),
    path('about/', views.AboutView.as_view(), name='about'),
    path('contacts/', views.ContactsView.as_view(), name='contacts'),
    path('reviews/', views.ReviewsListView.as_view(), name='reviews'),
    path('privacy/', views.PrivacyView.as_view(), name='privacy'),
    path('callback/', views.callback_request, name='callback'),
]