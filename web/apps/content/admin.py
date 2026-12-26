from django.contrib import admin
from .models import WebsiteContent, Service, Pricing


@admin.register(WebsiteContent)
class WebsiteContentAdmin(admin.ModelAdmin):
    list_display = ('title', 'slug', 'is_active', 'created_at')
    list_filter = ('is_active',)
    search_fields = ('title', 'slug')
    prepopulated_fields = {'slug': ('title',)}


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('title', 'price', 'is_active', 'created_at')
    list_filter = ('is_active',)
    search_fields = ('title', 'description')
    prepopulated_fields = {'slug': ('title',)}


@admin.register(Pricing)
class PricingAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'price',
        'duration',
        'is_active',
        'created_at',
    )
    list_filter = ('is_active',)
    search_fields = ('title', 'description')