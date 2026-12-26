
from decimal import Decimal, InvalidOperation

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.admin.views.decorators import staff_member_required
from django.db.models import Q

from .models import Payment
from orders.models import Order


@staff_member_required(login_url='/admin/login/')
def payment_list(request):
    query = request.GET.get('q', '').strip()

    payments = Payment.objects.select_related(
        'order', 'order__customer'
    ).all()

    if query:
        payments = payments.filter(
            Q(order__assignment_title__icontains=query) |
            Q(order__customer__full_name__icontains=query) |
            Q(order__customer__email__icontains=query) |
            Q(transaction_id__icontains=query) |
            Q(status__icontains=query) |
            Q(payment_method__icontains=query)
        )

    return render(request, 'payments/payment_list.html', {
        'payments': payments,
        'total_payments': Payment.objects.count(),
        'search_query': query,
    })


@staff_member_required(login_url='/admin/login/')
def payment_add(request):
    error = None
    orders = Order.objects.select_related('customer').all()

    if request.method == 'POST':
        order = Order.objects.filter(
            id=request.POST.get('order')
        ).first()

        try:
            amount = Decimal(request.POST.get('amount', '').strip())
            if not amount.is_finite() or amount <= 0:
                raise InvalidOperation
        except (InvalidOperation, ValueError, TypeError):
            amount = None

        payment_method = request.POST.get('payment_method')
        status = request.POST.get('status')
        transaction_id = request.POST.get('transaction_id', '').strip()

        if not order:
            error = 'Please select a valid order.'
        elif amount is None:
            error = 'Please enter a valid positive amount.'
        elif payment_method not in dict(Payment.PAYMENT_METHODS):
            error = 'Please select a valid payment method.'
        elif status not in dict(Payment.PAYMENT_STATUS):
            error = 'Please select a valid payment status.'
        else:
            Payment.objects.create(
                order=order,
                amount=amount,
                payment_method=payment_method,
                status=status,
                transaction_id=transaction_id
            )
            return redirect('payments:payment_list')

    return render(request, 'payments/payment_form.html', {
        'orders': orders,
        'payment_status_choices': Payment.PAYMENT_STATUS,
        'page_title': 'Add Payment',
        'button_text': 'Save Payment',
        'error': error,
    })


@staff_member_required(login_url='/admin/login/')
def payment_edit(request, payment_id):
    payment = get_object_or_404(Payment, id=payment_id)
    orders = Order.objects.select_related('customer').all()
    error = None

    if request.method == 'POST':
        order = Order.objects.filter(
            id=request.POST.get('order')
        ).first()

        try:
            amount = Decimal(request.POST.get('amount', '').strip())
            if not amount.is_finite() or amount <= 0:
                raise InvalidOperation
        except (InvalidOperation, ValueError, TypeError):
            amount = None

        payment_method = request.POST.get('payment_method')
        status = request.POST.get('status')
        transaction_id = request.POST.get('transaction_id', '').strip()

        if not order:
            error = 'Please select a valid order.'
        elif amount is None:
            error = 'Please enter a valid positive amount.'
        elif payment_method not in dict(Payment.PAYMENT_METHODS):
            error = 'Please select a valid payment method.'
        elif status not in dict(Payment.PAYMENT_STATUS):
            error = 'Please select a valid payment status.'
        else:
            payment.order = order
            payment.amount = amount
            payment.payment_method = payment_method
            payment.status = status
            payment.transaction_id = transaction_id
            payment.save()

            return redirect('payments:payment_list')

    return render(request, 'payments/payment_form.html', {
        'payment': payment,
        'orders': orders,
        'payment_status_choices': Payment.PAYMENT_STATUS,
        'page_title': 'Edit Payment',
        'button_text': 'Update Payment',
        'error': error,
    })


@staff_member_required(login_url='/admin/login/')
def payment_detail(request, payment_id):
    payment = get_object_or_404(
        Payment.objects.select_related('order', 'order__customer'),
        id=payment_id
    )

    return render(request, 'payments/payment_detail.html', {
        'payment': payment
    })


@staff_member_required(login_url='/admin/login/')
def payment_delete(request, payment_id):
    payment = get_object_or_404(Payment, id=payment_id)

    if request.method == 'POST':
        payment.delete()
        return redirect('payments:payment_list')

    return render(request, 'payments/payment_confirm_delete.html', {
        'payment': payment
    })
