
from django.shortcuts import render
from django.contrib.admin.views.decorators import staff_member_required

from customers.models import Customer
from orders.models import Order
from payments.models import Payment
from contact.models import ContactEnquiry


@staff_member_required(login_url='/admin/login/')
def dashboard(request):

    context = {
        'total_customers': Customer.objects.count(),
        'total_orders': Order.objects.count(),
        'total_payments': Payment.objects.count(),
        'total_enquiries': ContactEnquiry.objects.count(),

        'recent_orders': Order.objects.select_related(
            'customer'
        ).order_by('-created_at')[:5],

        'recent_enquiries': ContactEnquiry.objects.order_by(
            '-created_at'
        )[:5],
    }

    return render(request, 'admin_web/dashboard.html', context)
