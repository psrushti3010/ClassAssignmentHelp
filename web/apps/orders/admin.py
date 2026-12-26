
from django.contrib import admin
from .models import Order


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = (
        'assignment_title',
        'customer',
        'status',
        'created_at',
    )

    list_filter = ('status', 'created_at')
    search_fields = (
        'assignment_title',
        'customer__full_name',
        'customer__email',
    )

    ordering = ('-created_at',)
