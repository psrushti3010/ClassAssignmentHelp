
from django.shortcuts import render
from .models import WebsiteContent


def home(request):
    contents = WebsiteContent.objects.filter(is_active=True)

    return render(request, 'content/home.html', {
        'contents': contents
    })
