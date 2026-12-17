from django.urls import path
from .views import JobListCreateView, JobDetailView
from applications.views import JobApplicationsView

urlpatterns = [
    path('', JobListCreateView.as_view(), name='job_list_create'),
    path('<int:pk>/', JobDetailView.as_view(), name='job_detail'),
    path(
    '<int:job_id>/applications/',
    JobApplicationsView.as_view(),
    name='job-applications'
),
]