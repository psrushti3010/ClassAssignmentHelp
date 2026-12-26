
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.admin.views.decorators import staff_member_required
from django.db.models import Q

from .models import Customer


@staff_member_required(login_url='/admin/login/')
def customer_list(request):
    query = request.GET.get('q', '').strip()

    customers = Customer.objects.all()

    if query:
        customers = customers.filter(
            Q(full_name__icontains=query) |
            Q(email__icontains=query) |
            Q(contact_number__icontains=query)
        )

    return render(request, 'customers/customer_list.html', {
        'customers': customers,
        'total_customers': Customer.objects.count(),
        'search_query': query,
    })


@staff_member_required(login_url='/admin/login/')
def customer_add(request):
    error = None

    if request.method == 'POST':
        full_name = request.POST.get('full_name', '').strip()
        email = request.POST.get('email', '').strip()
        contact_number = request.POST.get('contact_number', '').strip()

        if not full_name or not email or not contact_number:
            error = 'Please fill in all fields.'
        elif Customer.objects.filter(email__iexact=email).exists():
            error = 'This email already exists.'
        else:
            Customer.objects.create(
                full_name=full_name,
                email=email,
                contact_number=contact_number
            )
            return redirect('customers:customer_list')

    return render(request, 'customers/customer_form.html', {
        'page_title': 'Add Customer',
        'button_text': 'Save Customer',
        'error': error,
    })


@staff_member_required(login_url='/admin/login/')
def customer_edit(request, customer_id):
    customer = get_object_or_404(Customer, id=customer_id)
    error = None

    if request.method == 'POST':
        full_name = request.POST.get('full_name', '').strip()
        email = request.POST.get('email', '').strip()
        contact_number = request.POST.get('contact_number', '').strip()

        if not full_name or not email or not contact_number:
            error = 'Please fill in all fields.'
        elif Customer.objects.filter(email__iexact=email).exclude(id=customer.id).exists():
            error = 'This email already exists.'
        else:
            customer.full_name = full_name
            customer.email = email
            customer.contact_number = contact_number
            customer.save()
            return redirect('customers:customer_list')

    return render(request, 'customers/customer_form.html', {
        'customer': customer,
        'page_title': 'Edit Customer',
        'button_text': 'Update Customer',
        'error': error,
    })


@staff_member_required(login_url='/admin/login/')
def customer_detail(request, customer_id):
    customer = get_object_or_404(Customer, id=customer_id)

    return render(request, 'customers/customer_detail.html', {
        'customer': customer,
    })


@staff_member_required(login_url='/admin/login/')
def customer_delete(request, customer_id):
    customer = get_object_or_404(Customer, id=customer_id)

    if request.method == 'POST':
        customer.delete()
        return redirect('customers:customer_list')

    return render(request, 'customers/customer_confirm_delete.html', {
        'customer': customer,
    })
