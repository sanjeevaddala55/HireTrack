from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):

    ROLE_CHOICES = [
        ('CANDIDATE', 'Candidate'),
        ('RECRUITER', 'Recruiter'),
    ]

    email = models.EmailField(unique=True)

    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES
    )

    def __str__(self):
        return self.username

class CandidateProfile(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='candidate_profile'
    )
    phone = models.CharField(max_length=15, blank=True)
    skills = models.TextField(blank=True)
    experience = models.PositiveIntegerField(default=0)
    location = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return self.user.username


class RecruiterProfile(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='recruiter_profile'
    )
    company_name = models.CharField(max_length=150)
    designation = models.CharField(max_length=100)

    def __str__(self):
        return self.user.username