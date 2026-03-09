from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from jobs.models import Employer, Candidate, JobListing, Inventory

class Command(BaseCommand):
    help = 'Populate database with sample data'

    def handle(self, *args, **kwargs):
        self.stdout.write(self.style.SUCCESS('Starting data population...'))

        # Create sample employer user
        employer_user, created = User.objects.get_or_create(
            username='employer1',
            defaults={
                'email': 'employer@example.com',
                'first_name': 'John',
                'last_name': 'Doe'
            }
        )

        # Create sample employer
        employer, created = Employer.objects.get_or_create(
            user=employer_user,
            defaults={
                'company_name': 'Tech Corp',
                'company_email': 'jobs@techcorp.com',
                'phone': '555-1234',
                'industry': 'Information Technology',
                'company_description': 'Leading tech company',
                'company_website': 'https://techcorp.com',
                'location': 'San Francisco, CA'
            }
        )

        # Create sample job listings
        job_titles = [
            {
                'title': 'Python Developer',
                'category': 'Backend',
                'experience_level': 'mid',
                'job_type': 'full-time',
                'salary_min': 80000,
                'salary_max': 120000
            },
            {
                'title': 'Frontend Developer',
                'category': 'Frontend',
                'experience_level': 'entry',
                'job_type': 'full-time',
                'salary_min': 60000,
                'salary_max': 90000
            },
            {
                'title': 'DevOps Engineer',
                'category': 'Infrastructure',
                'experience_level': 'senior',
                'job_type': 'full-time',
                'salary_min': 100000,
                'salary_max': 150000
            }
        ]

        for job_data in job_titles:
            JobListing.objects.get_or_create(
                employer=employer,
                title=job_data['title'],
                defaults={
                    'description': f'Looking for a {job_data["title"]}',
                    'requirements': 'Relevant experience required',
                    'category': job_data['category'],
                    'experience_level': job_data['experience_level'],
                    'job_type': job_data['job_type'],
                    'location': 'San Francisco, CA',
                    'remote': True,
                    'status': 'active',
                    'salary_min': job_data['salary_min'],
                    'salary_max': job_data['salary_max']
                }
            )

        # Create sample candidate user
        candidate_user, created = User.objects.get_or_create(
            username='candidate1',
            defaults={
                'email': 'candidate@example.com',
                'first_name': 'Jane',
                'last_name': 'Smith'
            }
        )

        # Create sample candidate
        candidate, created = Candidate.objects.get_or_create(
            user=candidate_user,
            defaults={
                'phone': '555-5678',
                'location': 'New York, NY',
                'experience_level': 'mid',
                'skills': 'Python, Django, REST APIs, PostgreSQL',
                'bio': 'Experienced software developer'
            }
        )

        self.stdout.write(self.style.SUCCESS('Sample data created successfully!'))
        self.stdout.write(self.style.WARNING(f'Employer: {employer.company_name}'))
        self.stdout.write(self.style.WARNING(f'Candidate: {candidate.user.first_name} {candidate.user.last_name}'))
        self.stdout.write(self.style.WARNING(f'Job Listings Created: {len(job_titles)}')