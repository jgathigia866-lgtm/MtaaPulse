
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from complaints.models import Complaint


@login_required
def home(request):
    total_reports = Complaint.objects.count()

    pending_reports = Complaint.objects.filter(
        status='pending'
    ).count()

    under_review_reports = Complaint.objects.filter(
        status='under_review'
    ).count()
    in_progress_reports = Complaint.objects.filter(
    status='in_progress'
).count()
    resolved_reports = Complaint.objects.filter(
        status='resolved'
    ).count()
    recent_reports = Complaint.objects.order_by('-created_at')[:5]
    map_reports = Complaint.objects.exclude(
    latitude__isnull=True
).exclude(
    longitude__isnull=True
).values(
    'title',
    'category',
    'status',
    'location_name',
    'latitude',
    'longitude'
)

    context = {
        'total_reports': total_reports,
        'pending_reports': pending_reports,
        'under_review_reports': under_review_reports,
        'in_progress_reports': in_progress_reports,
        'resolved_reports': resolved_reports,
        'recent_reports': recent_reports,
        'map_reports': map_reports,
    }

    return render(
        request,
        'dashboard/home.html',
        context
    )
