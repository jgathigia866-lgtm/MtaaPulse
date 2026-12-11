from django.urls import path
from . import views

urlpatterns = [
    path('report/', views.report_complaint, name='report_complaint'),
    path('my-reports/', views.my_complaints, name='my_complaints'),
    path(
        'my-reports/<str:reference_code>/',
        views.complaint_detail,
        name='complaint_detail'
    ),
    path('manage/', views.manage_complaints, name='manage_complaints'),
    path('api/reports/', views.ComplaintListAPIView.as_view(), name='api_reports'),
    path('api/reports/<int:pk>/', views.ComplaintDetailAPIView.as_view(), name='api_report_detail'),
    path('api/departments/', views.DepartmentListAPIView.as_view(), name='api_departments'),
]