
from django.urls import path
from . import views

app_name = 'contact'

urlpatterns = [
    path('', views.enquiry_list, name='enquiry_list'),
    path('<int:enquiry_id>/', views.enquiry_detail, name='enquiry_detail'),
    path('<int:enquiry_id>/edit/', views.enquiry_edit, name='enquiry_edit'),
    path('<int:enquiry_id>/delete/', views.enquiry_delete, name='enquiry_delete'),
]
