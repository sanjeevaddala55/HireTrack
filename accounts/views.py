from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from jobs.models import Job
from applications.models import JobApplication
from interviews.models import Interview
from rest_framework import generics
from rest_framework.permissions import AllowAny
from .serializers import CandidateRegisterSerializer
from .serializers import RecruiterRegisterSerializer
from .serializers import UserProfileSerializer

class CandidateRegisterView(generics.CreateAPIView):

    serializer_class = CandidateRegisterSerializer
    permission_classes = [AllowAny]
class RecruiterRegisterView(generics.CreateAPIView):

    serializer_class = RecruiterRegisterSerializer
    permission_classes = [AllowAny]
class UserProfileView(generics.RetrieveAPIView):

    serializer_class = UserProfileSerializer

class RecruiterDashboardView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        if request.user.role != 'RECRUITER':
            return Response(
                {'error': 'Only recruiters can access dashboard.'},
                status=403
            )

        jobs = Job.objects.filter(recruiter=request.user)

        applications = JobApplication.objects.filter(
            job__recruiter=request.user
        )

        interviews = Interview.objects.filter(
            application__job__recruiter=request.user
        )

        data = {
            'total_jobs': jobs.count(),

            'active_jobs': jobs.filter(
                is_active=True
            ).count(),

            'total_applications': applications.count(),

            'shortlisted': applications.filter(
                status='SHORTLISTED'
            ).count(),

            'rejected': applications.filter(
                status='REJECTED'
            ).count(),

            'selected': applications.filter(
                status='SELECTED'
            ).count(),

            'total_interviews': interviews.count(),

            'scheduled_interviews': interviews.filter(
                status='SCHEDULED'
            ).count(),

            'completed_interviews': interviews.filter(
                status='COMPLETED'
            ).count(),

            'cancelled_interviews': interviews.filter(
                status='CANCELLED'
            ).count(),
        }

        return Response(data)

class CandidateDashboardView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        if request.user.role != 'CANDIDATE':
            return Response(
                {'error': 'Only candidates can access dashboard.'},
                status=403
            )

        applications = JobApplication.objects.filter(
            candidate=request.user
        )

        interviews = Interview.objects.filter(
            application__candidate=request.user
        )

        data = {
            'total_applications': applications.count(),

            'applied': applications.filter(
                status='APPLIED'
            ).count(),

            'shortlisted': applications.filter(
                status='SHORTLISTED'
            ).count(),

            'rejected': applications.filter(
                status='REJECTED'
            ).count(),

            'selected': applications.filter(
                status='SELECTED'
            ).count(),

            'withdrawn': applications.filter(
                status='WITHDRAWN'
            ).count(),

            'total_interviews': interviews.count(),

            'scheduled_interviews': interviews.filter(
                status='SCHEDULED'
            ).count(),

            'completed_interviews': interviews.filter(
                status='COMPLETED'
            ).count(),
        }

        return Response(data)

