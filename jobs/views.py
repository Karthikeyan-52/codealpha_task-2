from rest_framework import viewsets, status, generics
from rest_framework.decorators import action, api_view
from rest_framework.response import Response
from rest_framework.parsers import MultiPartParser, FormParser
from django.utils import timezone
from django.db.models import Q
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.shortcuts import render
from .models import Employer, Candidate, Resume, JobListing, JobApplication
from .serializers import EmployerSerializer, CandidateSerializer, ResumeSerializer, JobListingSerializer, JobApplicationSerializer

def dashboard(request):
    """Render the dashboard homepage"""
    return render(request, 'dashboard.html')

class EmployerViewSet(viewsets.ModelViewSet):
    queryset = Employer.objects.all()
    serializer_class = EmployerSerializer

    @action(detail=False, methods=['get'])
    def my_listings(self, request):
        """Get all job listings for the current employer"""
        try:
            employer = Employer.objects.get(user=request.user)
            listings = employer.job_listings.all()
            serializer = JobListingSerializer(listings, many=True)
            return Response(serializer.data)
        except Employer.DoesNotExist:
            return Response({'error': 'Employer profile not found'}, status=status.HTTP_404_NOT_FOUND)

class CandidateViewSet(viewsets.ModelViewSet):
    queryset = Candidate.objects.all()
    serializer_class = CandidateSerializer

class ResumeViewSet(viewsets.ModelViewSet):
    queryset = Resume.objects.all()
    serializer_class = ResumeSerializer
    parser_classes = (MultiPartParser, FormParser)

    @action(detail=False, methods=['post'])
    def set_primary(self, request):
        """Set a resume as primary"""
        resume_id = request.data.get('resume_id')
        try:
            resume = Resume.objects.get(id=resume_id)
            # Unset all other primary resumes for this candidate
            Resume.objects.filter(candidate=resume.candidate, is_primary=True).update(is_primary=False)
            resume.is_primary = True
            resume.save()
            return Response({'success': True, 'message': 'Resume set as primary'})
        except Resume.DoesNotExist:
            return Response({'error': 'Resume not found'}, status=status.HTTP_404_NOT_FOUND)

class JobListingViewSet(viewsets.ModelViewSet):
    queryset = JobListing.objects.filter(status='active')
    serializer_class = JobListingSerializer

    def get_queryset(self):
        queryset = JobListing.objects.filter(status='active')
        
        # Filter by keyword
        keyword = self.request.query_params.get('keyword', None)
        if keyword:
            queryset = queryset.filter(
                Q(title__icontains=keyword) | 
                Q(description__icontains=keyword) |
                Q(category__icontains=keyword)
            )
        
        # Filter by experience level
        experience = self.request.query_params.get('experience_level', None)
        if experience:
            queryset = queryset.filter(experience_level=experience)
        
        # Filter by job type
        job_type = self.request.query_params.get('job_type', None)
        if job_type:
            queryset = queryset.filter(job_type=job_type)
        
        # Filter by location
        location = self.request.query_params.get('location', None)
        if location:
            queryset = queryset.filter(location__icontains=location)
        
        # Filter by remote
        remote = self.request.query_params.get('remote', None)
        if remote:
            queryset = queryset.filter(remote=remote.lower() == 'true')
        
        # Filter by category
        category = self.request.query_params.get('category', None)
        if category:
            queryset = queryset.filter(category=category)
        
        # Filter by salary range
        salary_min = self.request.query_params.get('salary_min', None)
        if salary_min:
            queryset = queryset.filter(salary_min__gte=salary_min)
        
        salary_max = self.request.query_params.get('salary_max', None)
        if salary_max:
            queryset = queryset.filter(salary_max__lte=salary_max)
        
        return queryset

    @action(detail=True, methods=['post'])
    def apply(self, request, pk=None):
        """Apply for a job"""
        job_listing = self.get_object()
        try:
            candidate = Candidate.objects.get(user=request.user)
        except Candidate.DoesNotExist:
            return Response({'error': 'Candidate profile not found'}, status=status.HTTP_404_NOT_FOUND)
        
        # Check if already applied
        if JobApplication.objects.filter(candidate=candidate, job_listing=job_listing).exists():
            return Response({'error': 'Already applied to this job'}, status=status.HTTP_400_BAD_REQUEST)
        
        resume_id = request.data.get('resume_id')
        cover_letter = request.data.get('cover_letter', '')
        
        try:
            resume = Resume.objects.get(id=resume_id, candidate=candidate)
        except Resume.DoesNotExist:
            return Response({'error': 'Resume not found'}, status=status.HTTP_404_NOT_FOUND)
        
        application = JobApplication.objects.create(
            candidate=candidate,
            job_listing=job_listing,
            resume=resume,
            cover_letter=cover_letter
        )
        
        serializer = JobApplicationSerializer(application)
        return Response(serializer.data, status=status.HTTP_201_CREATED)

class JobApplicationViewSet(viewsets.ModelViewSet):
    queryset = JobApplication.objects.all()
    serializer_class = JobApplicationSerializer

    @action(detail=False, methods=['get'])
    def my_applications(self, request):
        """Get all applications by current candidate"""
        try:
            candidate = Candidate.objects.get(user=request.user)
            applications = candidate.applications.all()
            serializer = self.get_serializer(applications, many=True)
            return Response(serializer.data)
        except Candidate.DoesNotExist:
            return Response({'error': 'Candidate profile not found'}, status=status.HTTP_404_NOT_FOUND)

    @action(detail=False, methods=['get'])
    def received_applications(self, request):
        """Get all applications received by employer"""
        try:
            employer = Employer.objects.get(user=request.user)
            applications = JobApplication.objects.filter(job_listing__employer=employer)
            serializer = self.get_serializer(applications, many=True)
            return Response(serializer.data)
        except Employer.DoesNotExist:
            return Response({'error': 'Employer profile not found'}, status=status.HTTP_404_NOT_FOUND)

    @action(detail=True, methods=['patch'])
    def update_status(self, request, pk=None):
        """Update application status"""
        application = self.get_object()
        new_status = request.data.get('status')
        
        if new_status not in ['applied', 'reviewing', 'shortlisted', 'rejected', 'accepted']:
            return Response({'error': 'Invalid status'}, status=status.HTTP_400_BAD_REQUEST)
        
        application.status = new_status
        if new_status in ['shortlisted', 'rejected', 'accepted']:
            application.reviewed_at = timezone.now()
        application.save()
        
        serializer = self.get_serializer(application)
        return Response(serializer.data)

    @action(detail=True, methods=['patch'])
    def add_feedback(self, request, pk=None):
        """Add feedback and rating to application"""
        application = self.get_object()
        rating = request.data.get('rating')
        feedback = request.data.get('feedback', '')
        
        if rating:
            if 1 <= int(rating) <= 5:
                application.rating = rating
            else:
                return Response({'error': 'Rating must be between 1 and 5'}, status=status.HTTP_400_BAD_REQUEST)
        
        if feedback:
            application.feedback = feedback
        
        application.save()
        serializer = self.get_serializer(application)
        return Response(serializer.data)

@api_view(['GET'])
def application_statistics(request):
    """Get application statistics for an employer"""
    try:
        employer = Employer.objects.get(user=request.user)
        applications = JobApplication.objects.filter(job_listing__employer=employer)
        
        stats = {
            'total_applications': applications.count(),
            'applied': applications.filter(status='applied').count(),
            'reviewing': applications.filter(status='reviewing').count(),
            'shortlisted': applications.filter(status='shortlisted').count(),
            'rejected': applications.filter(status='rejected').count(),
            'accepted': applications.filter(status='accepted').count(),
            'total_jobs_posted': employer.job_listings.count(),
            'active_jobs': employer.job_listings.filter(status='active').count(),
        }
        return Response(stats)
    except Employer.DoesNotExist:
        return Response({'error': 'Employer profile not found'}, status=status.HTTP_404_NOT_FOUND)

@api_view(['GET'])
def job_statistics(request):
    """Get statistics for a specific job listing"""
    job_id = request.query_params.get('job_id')
    try:
        job = JobListing.objects.get(id=job_id)
        applications = job.applications.all()
        
        stats = {
            'job_title': job.title,
            'total_applications': applications.count(),
            'applied': applications.filter(status='applied').count(),
            'reviewing': applications.filter(status='reviewing').count(),
            'shortlisted': applications.filter(status='shortlisted').count(),
            'rejected': applications.filter(status='rejected').count(),
            'accepted': applications.filter(status='accepted').count(),
        }
        return Response(stats)
    except JobListing.DoesNotExist:
        return Response({'error': 'Job listing not found'}, status=status.HTTP_404_NOT_FOUND)
