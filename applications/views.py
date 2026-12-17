from django.shortcuts import render
from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.permissions import BasePermission
from rest_framework.views import APIView
from django.shortcuts import get_object_or_404

from .models import JobApplication, ApplicationHistory
from .serializers import (
    JobApplicationSerializer,
    ApplicationHistorySerializer
)
from jobs.models import Job
class IsCandidate(BasePermission):

    def has_permission(self, request, view):
        return (
            request.user.is_authenticated
            and request.user.role == 'CANDIDATE'
        )


class JobApplicationCreateView(generics.CreateAPIView):

    serializer_class = JobApplicationSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(candidate=self.request.user)
    permission_classes = [IsAuthenticated, IsCandidate]

class MyApplicationsView(generics.ListAPIView):

    serializer_class = JobApplicationSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return JobApplication.objects.filter(
            candidate=self.request.user
        )


class ApplicationDetailView(generics.RetrieveAPIView):

    serializer_class = JobApplicationSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user

        if user.role == 'CANDIDATE':
            return JobApplication.objects.filter(candidate=user)

        return JobApplication.objects.filter(job__recruiter=user)


class WithdrawApplicationView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request, pk):

        application = get_object_or_404(
            JobApplication,
            pk=pk,
            candidate=request.user
        )

        if application.status in ['SELECTED', 'REJECTED']:
            return Response(
                {'error': 'Cannot withdraw this application.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        previous_status = application.status
        application.status = 'WITHDRAWN'
        application.save()

        ApplicationHistory.objects.create(
            application=application,
            previous_status=previous_status,
            new_status='WITHDRAWN',
            changed_by=request.user
        )

        return Response(
            {'message': 'Application withdrawn successfully.'},
            status=status.HTTP_200_OK
        )


class JobApplicationsView(generics.ListAPIView):

    serializer_class = JobApplicationSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        job = get_object_or_404(
            Job,
            pk=self.kwargs['job_id'],
            recruiter=self.request.user
        )

        return JobApplication.objects.filter(job=job)


class UpdateApplicationStatusView(APIView):

    permission_classes = [IsAuthenticated]

    def patch(self, request, pk):

        application = get_object_or_404(
            JobApplication,
            pk=pk,
            job__recruiter=request.user
        )

        new_status = request.data.get('status')

        valid_statuses = dict(JobApplication.STATUS_CHOICES)

        if new_status not in valid_statuses:
            return Response(
                {'error': 'Invalid application status.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        previous_status = application.status
        application.status = new_status
        application.save()

        ApplicationHistory.objects.create(
            application=application,
            previous_status=previous_status,
            new_status=new_status,
            changed_by=request.user
        )

        return Response(
            {'message': 'Application status updated successfully.'},
            status=status.HTTP_200_OK
        )

class ApplicationHistoryView(generics.ListAPIView):

    serializer_class = ApplicationHistorySerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):

        user = self.request.user

        if user.role == 'CANDIDATE':
            applications = JobApplication.objects.filter(
                candidate=user
            )

        else:
            applications = JobApplication.objects.filter(
                job__recruiter=user
            )

        return ApplicationHistory.objects.filter(
            application__in=applications
        ).order_by('-changed_at')