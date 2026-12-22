
from django.contrib import admin
from .models import WebsiteContent


@admin.register(WebsiteContent)
class WebsiteContentAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'slug',
        'is_active',
        'created_at',
    )

    list_filter = ('is_active', 'created_at')

    search_fields = ('title', 'description', 'slug')

    prepopulated_fields = {
        'slug': ('title',)
    }

    list_editable = ('is_active',)

    ordering = ('-created_at',)

    readonly_fields = ('created_at', 'updated_at')
