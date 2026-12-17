from django.shortcuts import render
from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from django.shortcuts import get_object_or_404

from .models import Interview
from .serializers import InterviewSerializer
from applications.models import JobApplication


class ScheduleInterviewView(generics.CreateAPIView):

    serializer_class = InterviewSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):

        application = get_object_or_404(
            JobApplication,
            pk=self.request.data.get('application'),
            job__recruiter=self.request.user
        )

        serializer.save(application=application)


class MyInterviewsView(generics.ListAPIView):

    serializer_class = InterviewSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):

        user = self.request.user

        if user.role == 'CANDIDATE':
            return Interview.objects.filter(
                application__candidate=user
            )

        return Interview.objects.filter(
            application__job__recruiter=user
        )


class InterviewDetailView(generics.RetrieveAPIView):

    serializer_class = InterviewSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):

        user = self.request.user

        if user.role == 'CANDIDATE':
            return Interview.objects.filter(
                application__candidate=user
            )

        return Interview.objects.filter(
            application__job__recruiter=user
        )
class RescheduleInterviewView(APIView):

    permission_classes = [IsAuthenticated]

    def patch(self, request, pk):

        interview = get_object_or_404(
            Interview,
            pk=pk,
            application__job__recruiter=request.user
        )

        if interview.status != 'SCHEDULED':
            return Response(
                {'error': 'Only scheduled interviews can be rescheduled.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        serializer = InterviewSerializer(
            interview,
            data=request.data,
            partial=True
        )

        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response(serializer.data)


class CancelInterviewView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request, pk):

        interview = get_object_or_404(
            Interview,
            pk=pk,
            application__job__recruiter=request.user
        )

        if interview.status != 'SCHEDULED':
            return Response(
                {'error': 'Only scheduled interviews can be cancelled.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        interview.status = 'CANCELLED'
        interview.save()

        return Response({
            'message': 'Interview cancelled successfully.'
        })


class InterviewFeedbackView(APIView):

    permission_classes = [IsAuthenticated]

    def patch(self, request, pk):

        interview = get_object_or_404(
            Interview,
            pk=pk,
            application__job__recruiter=request.user
        )

        if interview.status != 'COMPLETED':
            return Response(
                {'error': 'Complete the interview before adding feedback.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        feedback = request.data.get('feedback')

        if not feedback:
            return Response(
                {'error': 'Feedback is required.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        interview.feedback = feedback
        interview.save()

        return Response({
            'message': 'Feedback saved successfully.'
        })