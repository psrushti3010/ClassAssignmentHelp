from django.urls import path
from . import views

app_name = 'content'

urlpatterns = [
    # Home
    path('', views.home, name='home'),

    # Services
    path('services/', views.service_list, name='service_list'),
    path('services/add/', views.service_add, name='service_add'),
    path('services/<int:service_id>/', views.service_detail, name='service_detail'),
    path('services/<int:service_id>/edit/', views.service_edit, name='service_edit'),
    path('services/<int:service_id>/delete/', views.service_delete, name='service_delete'),

    # Pricing
    path('pricing/', views.pricing_list, name='pricing_list'),
    path('pricing/add/', views.pricing_add, name='pricing_add'),
    path('pricing/<int:pricing_id>/', views.pricing_detail, name='pricing_detail'),
    path('pricing/<int:pricing_id>/edit/', views.pricing_edit, name='pricing_edit'),
    path('pricing/<int:pricing_id>/delete/', views.pricing_delete, name='pricing_delete'),
]