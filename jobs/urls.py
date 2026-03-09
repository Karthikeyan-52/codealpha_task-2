from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'employers', views.EmployerViewSet)
router.register(r'candidates', views.CandidateViewSet)
router.register(r'resumes', views.ResumeViewSet)
router.register(r'jobs', views.JobListingViewSet, basename='job-listing')
router.register(r'applications', views.JobApplicationViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('reports/application-statistics/', views.application_statistics, name='application-statistics'),
    path('reports/job-statistics/', views.job_statistics, name='job-statistics'),
]