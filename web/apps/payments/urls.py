
from django.urls import path
from . import views

app_name = 'payments'

urlpatterns = [
    path('', views.payment_list, name='payment_list'),
    path('add/', views.payment_add, name='payment_add'),
    path('<int:payment_id>/', views.payment_detail, name='payment_detail'),
    path('<int:payment_id>/edit/', views.payment_edit, name='payment_edit'),
    path('<int:payment_id>/delete/', views.payment_delete, name='payment_delete'),
]
