# Job Board Platform

A comprehensive Django-based Job Board Platform with REST APIs for job listings, employers, candidates, and applications.

## Features
- **Job Listings Management**: Post, edit, and manage job listings
- **Job Search**: Advanced search with filters (keyword, experience level, job type, location, salary, remote, category)
- **Resume Management**: Upload and manage multiple resumes
- **Job Applications**: Apply for jobs with resume and cover letter
- **Application Tracking**: Track application status (applied, reviewing, shortlisted, rejected, accepted)
- **Employer Notifications**: Automatic notifications for received applications
- **Admin Panel**: Full admin interface for managing all entities
- **Reporting Features**: 
  - Application statistics by employer
  - Job listing statistics
  - User management

## Requirements

### System Requirements
- **Python 3.x** (3.8 or higher)
- **Django 4.2**
- **Django REST Framework**
- **pip** (Python package manager)

### Installation

The following packages are already installed:
- **Django 4.2** ✓
- **Django REST Framework** ✓

## Project Structure

```
task-2/
├── job_board/           # Main Django project
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── jobs/                # Jobs application
│   ├── models.py        # Database models
│   ├── views.py         # API views and viewsets
│   ├── serializers.py   # DRF serializers
│   ├── urls.py          # URL routing
│   ├── admin.py         # Admin configuration
│   └── migrations/
├── manage.py
└── db.sqlite3           # SQLite database
```

## Database Models

### 1. **Employer**
- Company information
- User relationship (one-to-one with Django User)
- Company details: name, email, phone, industry, website, location

### 2. **Candidate**
- User profile for job seekers
- User relationship (one-to-one with Django User)
- Skills, experience level, location, bio

### 3. **Resume**
- Resume documents (PDF, DOC, DOCX)
- Multiple resumes per candidate
- Primary resume indicator
- File validation

### 4. **JobListing**
- Job posting information
- Related to Employer
- Filters: title, category, experience level, job type (full-time, part-time, contract, freelance)
- Salary range, location, remote option
- Status: active, closed, draft
- Deadline tracking

### 5. **JobApplication**
- Tracks candidate applications to jobs
- Status: applied, reviewing, shortlisted, rejected, accepted
- Resume and cover letter attachment
- Rating and feedback from employer
- Unique constraint: one application per candidate per job

## API Endpoints

### Employer Endpoints
- `GET/POST /api/employers/` - List/create employers
- `GET /api/employers/{id}/` - Get employer details
- `GET /api/employers/my_listings/` - Get all job listings for employer
- `PUT/PATCH /api/employers/{id}/` - Update employer
- `DELETE /api/employers/{id}/` - Delete employer

### Candidate Endpoints
- `GET/POST /api/candidates/` - List/create candidates
- `GET /api/candidates/{id}/` - Get candidate details
- `PUT/PATCH /api/candidates/{id}/` - Update candidate
- `DELETE /api/candidates/{id}/` - Delete candidate

### Resume Endpoints
- `GET/POST /api/resumes/` - List/upload resumes
- `GET /api/resumes/{id}/` - Get resume details
- `POST /api/resumes/set_primary/` - Set primary resume
- `DELETE /api/resumes/{id}/` - Delete resume

### Job Listing Endpoints
- `GET /api/jobs/` - List active jobs (supports filters)
  - Query parameters: `keyword`, `experience_level`, `job_type`, `location`, `remote`, `category`, `salary_min`, `salary_max`
- `POST /api/jobs/` - Create job listing (employer only)
- `GET /api/jobs/{id}/` - Get job details
- `POST /api/jobs/{id}/apply/` - Apply for a job
- `PUT/PATCH /api/jobs/{id}/` - Update job listing
- `DELETE /api/jobs/{id}/` - Delete job listing

### Application Endpoints
- `GET /api/applications/` - List all applications
- `GET /api/applications/{id}/` - Get application details
- `GET /api/applications/my_applications/` - Get candidate's applications
- `GET /api/applications/received_applications/` - Get employer's received applications
- `PATCH /api/applications/{id}/update_status/` - Update application status
- `PATCH /api/applications/{id}/add_feedback/` - Add feedback and rating
- `DELETE /api/applications/{id}/` - Withdraw application

### Reporting Endpoints
- `GET /api/reports/application-statistics/` - Get application stats (employer)
- `GET /api/reports/job-statistics/?job_id={id}` - Get job statistics

## Setup Instructions

### Step 1: Navigate to the project folder
```bash
cd d:\project\intern\codealpha\task-2
```

### Step 2: (Optional) Create a virtual environment
```bash
python -m venv venv
venv\Scripts\activate
```

### Step 3: Install required packages
```bash
pip install django django-rest-framework
```
(Already installed, but if needed for fresh setup)

### Step 4: Apply migrations
```bash
python manage.py migrate
```

### Step 5: Create a superuser for admin access
```bash
python manage.py createsuperuser
```
Follow the prompts to create an admin account. Or use the setup account:
- Username: `admin`
- Password: `password123`

### Step 6: Run the development server
```bash
python manage.py runserver
```

The server will start at `http://127.0.0.1:8000/`

## Usage

### Access the Admin Panel
- URL: `http://127.0.0.1:8000/admin/`
- Login with your superuser credentials
- Manage employers, candidates, jobs, applications, and resumes

### Using the API

#### Example 1: Search for Jobs
```bash
GET http://127.0.0.1:8000/api/jobs/?keyword=python&experience_level=mid&location=New+York
```

#### Example 2: Apply for a Job
```bash
POST http://127.0.0.1:8000/api/jobs/1/apply/
{
  "resume_id": 1,
  "cover_letter": "I am interested in this position..."
}
```

#### Example 3: Update Application Status
```bash
PATCH http://127.0.0.1:8000/api/applications/1/update_status/
{
  "status": "shortlisted"
}
```

#### Example 4: Get Application Statistics
```bash
GET http://127.0.0.1:8000/api/reports/application-statistics/
```

Response:
```json
{
  "total_applications": 45,
  "applied": 30,
  "reviewing": 10,
  "shortlisted": 4,
  "rejected": 1,
  "accepted": 0,
  "total_jobs_posted": 5,
  "active_jobs": 3
}
```

## Key Features Implementation

### 1. Advanced Job Search
- Filter by keyword (title, description, category)
- Filter by experience level
- Filter by job type (full-time, part-time, contract, freelance)
- Filter by location
- Filter by remote availability
- Filter by salary range

### 2. Resume Management
- Upload multiple resumes
- Set primary resume
- File validation (PDF, DOC, DOCX only)
- Auto-attachment to applications

### 3. Application Tracking
- Status workflow: applied → reviewing → shortlisted/rejected → accepted
- Rating system (1-5 stars)
- Feedback from employers
- Application count per job
- Application timestamp tracking

### 4. Employer Notifications
- Successfully applied notifications
- Status change tracking
- Application history

### 5. Admin Features
- Full CRUD operations for all entities
- Search and filter capabilities
- Bulk actions support
- Data validation

### 6. Reporting & Analytics
- Application statistics by employer
- Job-specific statistics
- Status distribution
- Historical data tracking

## Default Admin Credentials (If created during setup)
- **Username**: admin
- **Password**: password123

## Troubleshooting

### Port Already in Use
If port 8000 is already in use, specify a different port:
```bash
python manage.py runserver 8001
```

### Database Errors
If you encounter database errors, reset the database:
```bash
python manage.py migrate --zero jobs
python manage.py migrate jobs
```

### Permission Errors
Ensure you have the correct permissions for the database file:
```bash
python manage.py migrate --run-syncdb
```

## API Best Practices

1. Always authenticate requests when needed
2. Use appropriate HTTP methods (GET, POST, PUT, PATCH, DELETE)
3. Include proper Content-Type headers (application/json)
4. Handle error responses gracefully
5. Use pagination for large result sets

## Future Enhancements

- User authentication and JWT tokens
- Email notifications for status changes
- File upload progress tracking
- Advanced reporting dashboard
- Integration with email service for notifications
- Interview scheduling system
- Skills verification system

## Support

For issues or questions, refer to:
- Django Documentation: https://docs.djangoproject.com/
- Django REST Framework: https://www.django-rest-framework.org/
- SQLite Documentation: https://www.sqlite.org/docs.html