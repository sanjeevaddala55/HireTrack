from rest_framework import serializers
from django.utils import timezone
from django.core.validators import FileExtensionValidator

from .models import JobApplication, ApplicationHistory
from jobs.models import Job


class JobApplicationSerializer(serializers.ModelSerializer):

    candidate = serializers.StringRelatedField(read_only=True)

    job = serializers.PrimaryKeyRelatedField(
        queryset=Job.objects.filter(is_active=True)
    )

    resume = serializers.FileField(
        validators=[
            FileExtensionValidator(allowed_extensions=['pdf'])
        ]
    )

    class Meta:
        model = JobApplication
        fields = '__all__'
        read_only_fields = ['candidate', 'status', 'applied_at']

    def validate_job(self, job):

        if job.deadline < timezone.localdate():
            raise serializers.ValidationError(
                "This job deadline has passed."
            )

        return job

    def validate(self, attrs):

        request = self.context.get('request')

        if request and JobApplication.objects.filter(
            candidate=request.user,
            job=attrs.get('job')
        ).exists():

            raise serializers.ValidationError(
                "You have already applied for this job."
            )

        return attrs


class ApplicationHistorySerializer(serializers.ModelSerializer):

    changed_by = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = ApplicationHistory
        fields = '__all__'
        