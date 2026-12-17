from rest_framework import serializers
from .models import User, CandidateProfile, RecruiterProfile


class CandidateRegisterSerializer(serializers.ModelSerializer):

    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password']

    def create(self, validated_data):

        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password'],
            role='CANDIDATE'
        )

        CandidateProfile.objects.create(user=user)

        return user
class RecruiterRegisterSerializer(serializers.ModelSerializer):

    password = serializers.CharField(write_only=True)
    company_name = serializers.CharField()
    designation = serializers.CharField()

    class Meta:
        model = User
        fields = [
            'username',
            'email',
            'password',
            'company_name',
            'designation'
        ]

    def create(self, validated_data):

        company_name = validated_data.pop('company_name')
        designation = validated_data.pop('designation')

        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password'],
            role='RECRUITER'
        )

        RecruiterProfile.objects.create(
            user=user,
            company_name=company_name,
            designation=designation
        )

        return user

    def to_representation(self, instance):

        return {
            'username': instance.username,
            'email': instance.email,
            'company_name': instance.recruiter_profile.company_name,
            'designation': instance.recruiter_profile.designation
        }

        
class CandidateProfileSerializer(serializers.ModelSerializer):

    class Meta:
        model = CandidateProfile
        fields = [
            'phone',
            'skills',
            'experience',
            'location'
        ]
class RecruiterProfileSerializer(serializers.ModelSerializer):

    class Meta:
        model = RecruiterProfile
        fields = [
            'company_name',
            'designation'
        ]
class UserProfileSerializer(serializers.ModelSerializer):

    profile = serializers.SerializerMethodField()

    class Meta:
        model = User
        fields = [
            'username',
            'email',
            'role',
            'profile'
        ]

    def get_profile(self, instance):

        if instance.role == 'CANDIDATE':
            return CandidateProfileSerializer(
                instance.candidate_profile
            ).data

        elif instance.role == 'RECRUITER':
            return RecruiterProfileSerializer(
                instance.recruiter_profile
            ).data