from django.urls import path
from .views import (
    CandidateRegisterView,
    RecruiterRegisterView,
    UserProfileView,
    RecruiterDashboardView,
)
from .views import CandidateDashboardView


urlpatterns = [
    path(
        'register/candidate/',
        CandidateRegisterView.as_view(),
        name='candidate_register'
    ),
    path(
        'register/recruiter/',
        RecruiterRegisterView.as_view(),
        name='recruiter_register'
    ),
    path('profile/', UserProfileView.as_view(), name='user_profile'),
    path(
    'dashboard/',
    RecruiterDashboardView.as_view(),
    name='recruiter_dashboard'
    ),
    path(
    'candidate-dashboard/',
    CandidateDashboardView.as_view(),
    name='candidate_dashboard'
    ),
]