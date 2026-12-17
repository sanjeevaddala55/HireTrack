from django.urls import path

from .views import (
    JobApplicationCreateView,
    MyApplicationsView,
    ApplicationDetailView,
    WithdrawApplicationView,
    UpdateApplicationStatusView,
    ApplicationHistoryView
)

urlpatterns = [
    path('', JobApplicationCreateView.as_view(), name='apply-job'),

    path(
        'my-applications/',
        MyApplicationsView.as_view(),
        name='my-applications'
    ),

    path(
        '<int:pk>/',
        ApplicationDetailView.as_view(),
        name='application-detail'
    ),

    path(
        '<int:pk>/withdraw/',
        WithdrawApplicationView.as_view(),
        name='withdraw-application'
    ),

    path(
        '<int:pk>/status/',
        UpdateApplicationStatusView.as_view(),
        name='update-application-status'
    ),
    path(
    'history/',
    ApplicationHistoryView.as_view(),
    name='application-history'
    ),
]