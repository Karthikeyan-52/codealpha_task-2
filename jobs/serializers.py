from rest_framework import serializers
from .models import Employer, Candidate, Resume, JobListing, JobApplication
from django.contrib.auth.models import User

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name']

class EmployerSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)

    class Meta:
        model = Employer
        fields = '__all__'

class CandidateSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    skills_list = serializers.SerializerMethodField()

    class Meta:
        model = Candidate
        fields = '__all__'

    def get_skills_list(self, obj):
        return [skill.strip() for skill in obj.skills.split(',')]

class ResumeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Resume
        fields = '__all__'

class JobListingSerializer(serializers.ModelSerializer):
    employer = EmployerSerializer(read_only=True)
    application_count = serializers.SerializerMethodField()

    class Meta:
        model = JobListing
        fields = '__all__'

    def get_application_count(self, obj):
        return obj.applications.count()

class JobApplicationSerializer(serializers.ModelSerializer):
    candidate = CandidateSerializer(read_only=True)
    job_listing = JobListingSerializer(read_only=True)
    resume = ResumeSerializer(read_only=True)

    class Meta:
        model = JobApplication
        fields = '__all__'