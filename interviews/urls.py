from django.urls import path

from .views import (
    ScheduleInterviewView,
    MyInterviewsView,
    InterviewDetailView,
    RescheduleInterviewView,
    CancelInterviewView,
    InterviewFeedbackView
)

urlpatterns = [
    path(
        'schedule/',
        ScheduleInterviewView.as_view(),
        name='schedule-interview'
    ),

    path(
        'my-interviews/',
        MyInterviewsView.as_view(),
        name='my-interviews'
    ),

    path(
        '<int:pk>/',
        InterviewDetailView.as_view(),
        name='interview-detail'
    ),path(
    '<int:pk>/reschedule/',
    RescheduleInterviewView.as_view(),
    name='reschedule-interview'
    ),

    path(
        '<int:pk>/cancel/',
        CancelInterviewView.as_view(),
        name='cancel-interview'
    ),

    path(
        '<int:pk>/feedback/',
        InterviewFeedbackView.as_view(),
        name='interview-feedback'
    ),
]