from django.contrib import admin
from .models import Employer, Candidate, Resume, JobListing, JobApplication

@admin.register(Employer)
class EmployerAdmin(admin.ModelAdmin):
    list_display = ('company_name', 'user', 'industry', 'location', 'created_at')
    list_filter = ('industry', 'created_at')
    search_fields = ('company_name', 'user__username')

@admin.register(Candidate)
class CandidateAdmin(admin.ModelAdmin):
    list_display = ('get_full_name', 'user', 'experience_level', 'location', 'created_at')
    list_filter = ('experience_level', 'created_at')
    search_fields = ('user__username', 'user__first_name', 'user__last_name')
    
    def get_full_name(self, obj):
        return f"{obj.user.first_name} {obj.user.last_name}"
    get_full_name.short_description = 'Name'

@admin.register(Resume)
class ResumeAdmin(admin.ModelAdmin):
    list_display = ('title', 'candidate', 'is_primary', 'uploaded_at')
    list_filter = ('is_primary', 'uploaded_at')
    search_fields = ('title', 'candidate__user__username')

@admin.register(JobListing)
class JobListingAdmin(admin.ModelAdmin):
    list_display = ('title', 'employer', 'job_type', 'experience_level', 'status', 'created_at')
    list_filter = ('status', 'job_type', 'experience_level', 'created_at')
    search_fields = ('title', 'employer__company_name', 'category')

@admin.register(JobApplication)
class JobApplicationAdmin(admin.ModelAdmin):
    list_display = ('get_candidate', 'job_listing', 'status', 'applied_at', 'rating')
    list_filter = ('status', 'applied_at')
    search_fields = ('candidate__user__username', 'job_listing__title')
    
    def get_candidate(self, obj):
        return f"{obj.candidate.user.first_name} {obj.candidate.user.last_name}"
    get_candidate.short_description = 'Candidate'
