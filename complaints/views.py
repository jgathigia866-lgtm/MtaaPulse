
from django.shortcuts import render, redirect
from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from complaints.models import Complaint
from .forms import ComplaintForm
from django.contrib.auth.decorators import user_passes_test
from .models import Complaint, StatusUpdate, Department
from .geocoding import get_coordinates
from rest_framework import generics
from rest_framework.permissions import AllowAny, IsAuthenticated
from .serializers import ComplaintSerializer, DepartmentSerializer
from .models import Complaint, Department
from django.core.paginator import Paginator
from django.contrib import messages

@login_required
def report_complaint(request):
    if request.method == 'POST':
        form = ComplaintForm(request.POST, request.FILES)

        if form.is_valid():
            complaint = form.save(commit=False)
            complaint.reporter = request.user
            complaint.department = assign_department(complaint.category)

            coordinates = get_coordinates(complaint.location_name)

            if coordinates:
                complaint.latitude = coordinates['latitude']
                complaint.longitude = coordinates['longitude']

            complaint.save()

            messages.success(
                request,
                f'Your report has been submitted successfully! Reference number: {complaint.reference_code}'
            )

            return redirect('my_complaints')
    else:
        form = ComplaintForm()

    return render(request, 'complaints/report.html', {'form': form})
@login_required
def my_complaints(request):
    complaints = Complaint.objects.filter(
        reporter=request.user
    ).order_by('-created_at')

    return render(
        request,
        'complaints/my_complaints.html',
        {'complaints': complaints}
    )
@login_required
def complaint_detail(request, reference_code):
    if request.user.is_staff:
        complaint = get_object_or_404(
            Complaint,
            reference_code=reference_code
        )
    else:
        complaint = get_object_or_404(
            Complaint,
            reference_code=reference_code,
            reporter=request.user
        )

    status_updates = complaint.status_updates.order_by('-created_at')

    return render(request, 'complaints/complaint_detail.html', {
        'complaint': complaint,
        'status_updates': status_updates,
    })
    complaint = Complaint.objects.get(
        reference_code=reference_code,
        reporter=request.user
    )

    return render(
        request,
        'complaints/complaint_detail.html',
        {'complaint': complaint}
    )

@user_passes_test(lambda user: user.is_staff)
def manage_complaints(request):
    if request.method == 'POST':
        complaint_id = request.POST.get('complaint_id')
        new_status = request.POST.get('status')
        note = request.POST.get('note', '').strip()

        complaint = Complaint.objects.get(id=complaint_id)

        valid_statuses = dict(Complaint.STATUS_CHOICES)

        if new_status in valid_statuses:
            status_changed = complaint.status != new_status

            if status_changed:
                complaint.status = new_status
                complaint.save()

            if status_changed or note:
                StatusUpdate.objects.create(
                    complaint=complaint,
                    status=new_status,
                    note=note,
                    changed_by=request.user
                )
                messages.success(
    request,
    f'Report {complaint.reference_code} has been updated successfully.'
)

        return redirect('manage_complaints')


    department_id = request.GET.get('department')
    search_query = request.GET.get('search', '')
    category = request.GET.get('category', '')


    complaints = Complaint.objects.all().order_by('-created_at')

    if search_query:
        complaints = complaints.filter(
            Q(title__icontains=search_query) |
            Q(reference_code__icontains=search_query) |
            Q(location_name__icontains=search_query)
        )
    if department_id:
        complaints = complaints.filter(department_id=department_id)
    if category:
        complaints = complaints.filter(category=category)

    departments = Department.objects.all()
    categories = Complaint.CATEGORY_CHOICES
    paginator = Paginator(complaints, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(
        request,
        'complaints/manage_complaints.html',
        {
            'complaints': page_obj,
            'departments': departments,
            'categories': categories,
            'selected_department': department_id,
            'selected_category': category,
            'page_obj': page_obj,
        }
    )


class ComplaintListAPIView(generics.ListAPIView):
    serializer_class = ComplaintSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        if self.request.user.is_staff:
            return Complaint.objects.all().order_by('-created_at')

        return Complaint.objects.filter(
            reporter=self.request.user
        ).order_by('-created_at')
class ComplaintDetailAPIView(generics.RetrieveAPIView):
    serializer_class = ComplaintSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        if self.request.user.is_staff:
            return Complaint.objects.all()

        return Complaint.objects.filter(
            reporter=self.request.user
        )
class DepartmentListAPIView(generics.ListAPIView):
    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer
    permission_classes = [AllowAny]
def assign_department(category):
    department_mapping = {
        'roads': 'Roads and Transport',
        'water': 'Water and Sanitation',
        'garbage': 'Waste Management',
        'streetlights': 'Public Lighting',
        'drainage': 'Drainage',
    }

    department_name = department_mapping.get(category)

    if department_name:
        return Department.objects.filter(name=department_name).first()

    return None