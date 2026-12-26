
from decimal import Decimal, InvalidOperation

from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.admin.views.decorators import staff_member_required
from django.db.models import Q
from django.utils.text import slugify

from .models import WebsiteContent, Service, Pricing


def home(request):
    contents = WebsiteContent.objects.filter(is_active=True)

    return render(request, 'content/home.html', {
        'contents': contents
    })


# SERVICES MANAGEMENT

@staff_member_required(login_url='/admin/login/')
def service_list(request):
    services = Service.objects.all()
    search_query = request.GET.get('q', '').strip()

    if search_query:
        services = services.filter(
            Q(title__icontains=search_query) |
            Q(description__icontains=search_query)
        )

    return render(request, 'content/service_list.html', {
        'services': services,
        'total_services': services.count(),
        'search_query': search_query,
    })


@staff_member_required(login_url='/admin/login/')
def service_add(request):
    if request.method == 'POST':
        title = request.POST.get('title', '').strip()
        description = request.POST.get('description', '').strip()
        price = request.POST.get('price', '').strip()
        is_active = request.POST.get('is_active') == 'on'

        if title and description and price:
            try:
                price_value = Decimal(price)

                if price_value <= 0:
                    raise InvalidOperation

                slug = slugify(title) or 'service'
                original_slug = slug
                counter = 1

                while Service.objects.filter(slug=slug).exists():
                    slug = f'{original_slug}-{counter}'
                    counter += 1

                Service.objects.create(
                    title=title,
                    slug=slug,
                    description=description,
                    price=price_value,
                    is_active=is_active,
                )

                return redirect('content:service_list')

            except (InvalidOperation, ValueError):
                pass

    return render(request, 'content/service_form.html', {
        'service': None,
        'form_title': 'Add Service',
    })


@staff_member_required(login_url='/admin/login/')
def service_detail(request, service_id):
    service = get_object_or_404(Service, id=service_id)

    return render(request, 'content/service_detail.html', {
        'service': service,
    })


@staff_member_required(login_url='/admin/login/')
def service_edit(request, service_id):
    service = get_object_or_404(Service, id=service_id)

    if request.method == 'POST':
        title = request.POST.get('title', '').strip()
        description = request.POST.get('description', '').strip()
        price = request.POST.get('price', '').strip()
        is_active = request.POST.get('is_active') == 'on'

        if title and description and price:
            try:
                price_value = Decimal(price)

                if price_value <= 0:
                    raise InvalidOperation

                slug = slugify(title) or 'service'
                original_slug = slug
                counter = 1

                while Service.objects.filter(slug=slug).exclude(id=service.id).exists():
                    slug = f'{original_slug}-{counter}'
                    counter += 1

                service.title = title
                service.slug = slug
                service.description = description
                service.price = price_value
                service.is_active = is_active
                service.save()

                return redirect('content:service_list')

            except (InvalidOperation, ValueError):
                pass

    return render(request, 'content/service_form.html', {
        'service': service,
        'form_title': 'Edit Service',
    })


@staff_member_required(login_url='/admin/login/')
def service_delete(request, service_id):
    service = get_object_or_404(Service, id=service_id)

    if request.method == 'POST':
        service.delete()
        return redirect('content:service_list')

    return render(request, 'content/service_confirm_delete.html', {
        'service': service,
    })


# PRICING MANAGEMENT

@staff_member_required(login_url='/admin/login/')
def pricing_list(request):
    pricing_plans = Pricing.objects.all()
    search_query = request.GET.get('q', '').strip()

    if search_query:
        pricing_plans = pricing_plans.filter(
            Q(title__icontains=search_query) |
            Q(description__icontains=search_query) |
            Q(duration__icontains=search_query)
        )

    return render(request, 'content/pricing_list.html', {
        'pricing_plans': pricing_plans,
        'total_pricing': pricing_plans.count(),
        'search_query': search_query,
    })


@staff_member_required(login_url='/admin/login/')
def pricing_add(request):
    if request.method == 'POST':
        title = request.POST.get('title', '').strip()
        description = request.POST.get('description', '').strip()
        price = request.POST.get('price', '').strip()
        duration = request.POST.get('duration', '').strip()
        is_active = request.POST.get('is_active') == 'on'

        if title and price:
            try:
                price_value = Decimal(price)

                if price_value <= 0:
                    raise InvalidOperation

                Pricing.objects.create(
                    title=title,
                    description=description,
                    price=price_value,
                    duration=duration,
                    is_active=is_active,
                )

                return redirect('content:pricing_list')

            except (InvalidOperation, ValueError):
                pass

    return render(request, 'content/pricing_form.html', {
        'pricing': None,
        'form_title': 'Add Pricing Plan',
    })


@staff_member_required(login_url='/admin/login/')
def pricing_detail(request, pricing_id):
    pricing = get_object_or_404(Pricing, id=pricing_id)

    return render(request, 'content/pricing_detail.html', {
        'pricing': pricing,
    })


@staff_member_required(login_url='/admin/login/')
def pricing_edit(request, pricing_id):
    pricing = get_object_or_404(Pricing, id=pricing_id)

    if request.method == 'POST':
        title = request.POST.get('title', '').strip()
        description = request.POST.get('description', '').strip()
        price = request.POST.get('price', '').strip()
        duration = request.POST.get('duration', '').strip()
        is_active = request.POST.get('is_active') == 'on'

        if title and price:
            try:
                price_value = Decimal(price)

                if price_value <= 0:
                    raise InvalidOperation

                pricing.title = title
                pricing.description = description
                pricing.price = price_value
                pricing.duration = duration
                pricing.is_active = is_active
                pricing.save()

                return redirect('content:pricing_list')

            except (InvalidOperation, ValueError):
                pass

    return render(request, 'content/pricing_form.html', {
        'pricing': pricing,
        'form_title': 'Edit Pricing Plan',
    })


@staff_member_required(login_url='/admin/login/')
def pricing_delete(request, pricing_id):
    pricing = get_object_or_404(Pricing, id=pricing_id)

    if request.method == 'POST':
        pricing.delete()
        return redirect('content:pricing_list')

    return render(request, 'content/pricing_confirm_delete.html', {
        'pricing': pricing,
    })
