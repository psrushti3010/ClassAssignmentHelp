
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.admin.views.decorators import staff_member_required
from django.db.models import Q
from .models import ContactEnquiry


@staff_member_required(login_url='/admin/login/')
def enquiry_list(request):
    enquiries = ContactEnquiry.objects.all()

    search_query = request.GET.get('q', '').strip()

    if search_query:
        enquiries = enquiries.filter(
            Q(full_name__icontains=search_query) |
            Q(email__icontains=search_query) |
            Q(subject__icontains=search_query) |
            Q(status__icontains=search_query)
        )

    context = {
        'enquiries': enquiries,
        'total_enquiries': enquiries.count(),
        'search_query': search_query,
    }

    return render(request, 'contact/enquiry_list.html', context)


@staff_member_required(login_url='/admin/login/')
def enquiry_detail(request, enquiry_id):
    enquiry = get_object_or_404(ContactEnquiry, id=enquiry_id)

    return render(request, 'contact/enquiry_detail.html', {
        'enquiry': enquiry,
    })


@staff_member_required(login_url='/admin/login/')
def enquiry_edit(request, enquiry_id):
    enquiry = get_object_or_404(ContactEnquiry, id=enquiry_id)

    if request.method == 'POST':
        status = request.POST.get('status', '')

        valid_statuses = dict(ContactEnquiry.STATUS_CHOICES)

        if status in valid_statuses:
            enquiry.status = status
            enquiry.save()
            return redirect('contact:enquiry_list')

    context = {
        'enquiry': enquiry,
        'status_choices': ContactEnquiry.STATUS_CHOICES,
    }

    return render(request, 'contact/enquiry_form.html', context)


@staff_member_required(login_url='/admin/login/')
def enquiry_delete(request, enquiry_id):
    enquiry = get_object_or_404(ContactEnquiry, id=enquiry_id)

    if request.method == 'POST':
        enquiry.delete()
        return redirect('contact:enquiry_list')

    return render(request, 'contact/enquiry_confirm_delete.html', {
        'enquiry': enquiry,
    })
