from rest_framework import serializers
from .models import Job


class JobSerializer(serializers.ModelSerializer):

    recruiter = serializers.ReadOnlyField(
        source='recruiter.username'
    )

    class Meta:
        model = Job
        fields = [
            'id',
            'recruiter',
            'title',
            'description',
            'requirements',
            'location',
            'salary',
            'job_type',
            'deadline',
            'is_active',
            'created_at'
        ]

        read_only_fields = ['id', 'recruiter', 'created_at']
        