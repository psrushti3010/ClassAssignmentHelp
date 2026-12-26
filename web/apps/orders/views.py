
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.admin.views.decorators import staff_member_required
from django.db.models import Q

from .models import Order
from customers.models import Customer


@staff_member_required(login_url='/admin/login/')
def order_list(request):
    query = request.GET.get('q', '').strip()

    orders = Order.objects.select_related('customer').all()

    if query:
        orders = orders.filter(
            Q(assignment_title__icontains=query) |
            Q(customer__full_name__icontains=query) |
            Q(customer__email__icontains=query) |
            Q(status__icontains=query)
        )

    return render(request, 'orders/order_list.html', {
        'orders': orders,
        'total_orders': Order.objects.count(),
        'search_query': query,
    })


@staff_member_required(login_url='/admin/login/')
def order_add(request):
    error = None
    customers = Customer.objects.all()

    if request.method == 'POST':
        customer_id = request.POST.get('customer')
        assignment_title = request.POST.get('assignment_title', '').strip()
        description = request.POST.get('description', '').strip()
        status = request.POST.get('status', 'pending')

        customer = Customer.objects.filter(id=customer_id).first()

        valid_statuses = dict(Order.STATUS_CHOICES)

        if not customer:
            error = 'Please select a valid customer.'
        elif not assignment_title or not description:
            error = 'Please fill in all required fields.'
        elif status not in valid_statuses:
            error = 'Please select a valid status.'
        else:
            Order.objects.create(
                customer=customer,
                assignment_title=assignment_title,
                description=description,
                status=status
            )
            return redirect('orders:order_list')

    return render(request, 'orders/order_form.html', {
        'customers': customers,
        'page_title': 'Add Order',
        'button_text': 'Save Order',
        'error': error,
    })


@staff_member_required(login_url='/admin/login/')
def order_edit(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    customers = Customer.objects.all()
    error = None

    if request.method == 'POST':
        customer_id = request.POST.get('customer')
        assignment_title = request.POST.get('assignment_title', '').strip()
        description = request.POST.get('description', '').strip()
        status = request.POST.get('status', 'pending')

        customer = Customer.objects.filter(id=customer_id).first()
        valid_statuses = dict(Order.STATUS_CHOICES)

        if not customer:
            error = 'Please select a valid customer.'
        elif not assignment_title or not description:
            error = 'Please fill in all required fields.'
        elif status not in valid_statuses:
            error = 'Please select a valid status.'
        else:
            order.customer = customer
            order.assignment_title = assignment_title
            order.description = description
            order.status = status
            order.save()
            return redirect('orders:order_list')

    return render(request, 'orders/order_form.html', {
        'order': order,
        'customers': customers,
        'page_title': 'Edit Order',
        'button_text': 'Update Order',
        'error': error,
    })


@staff_member_required(login_url='/admin/login/')
def order_detail(request, order_id):
    order = get_object_or_404(
        Order.objects.select_related('customer'),
        id=order_id
    )

    return render(request, 'orders/order_detail.html', {
        'order': order,
    })


@staff_member_required(login_url='/admin/login/')
def order_delete(request, order_id):
    order = get_object_or_404(Order, id=order_id)

    if request.method == 'POST':
        order.delete()
        return redirect('orders:order_list')

    return render(request, 'orders/order_confirm_delete.html', {
        'order': order,
    })
