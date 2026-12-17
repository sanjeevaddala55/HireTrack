from django.shortcuts import render
from rest_framework import generics
from rest_framework.permissions import BasePermission, SAFE_METHODS
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from .models import Job
from .serializers import JobSerializer


class IsRecruiterOrReadOnly(BasePermission):

    def has_permission(self, request, view):

        if request.method in SAFE_METHODS:
            return request.user.is_authenticated

        return (
            request.user.is_authenticated
            and request.user.role == 'RECRUITER'
        )


class JobListCreateView(generics.ListCreateAPIView):

    serializer_class = JobSerializer
    permission_classes = [IsRecruiterOrReadOnly]
    filter_backends = [DjangoFilterBackend, SearchFilter]

    filterset_fields = ['location', 'job_type', 'is_active']

    search_fields = ['title', 'description']
    ordering_fields = ['created_at', 'salary']
    ordering = ['-created_at']

    def get_queryset(self):

        user = self.request.user

        if user.role == 'CANDIDATE':
            return Job.objects.filter(is_active=True)

        elif user.role == 'RECRUITER':
            return Job.objects.filter(recruiter=user)

        return Job.objects.none()

    def perform_create(self, serializer):

        serializer.save(recruiter=self.request.user)
# Create your views here.
class JobDetailView(generics.RetrieveUpdateDestroyAPIView):

    serializer_class = JobSerializer
    permission_classes = [IsRecruiterOrReadOnly]

    def get_queryset(self):
        user = self.request.user

        if user.role == 'CANDIDATE':
            return Job.objects.filter(is_active=True)

        elif user.role == 'RECRUITER':
            return Job.objects.filter(recruiter=user)

        return Job.objects.none()