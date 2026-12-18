# HireTrack – Job Portal REST API

HireTrack is a Job Portal backend application developed using Python, Django REST Framework, and MySQL.

## Technologies Used
- Python
- Django
- Django REST Framework
- MySQL
- JWT Authentication
- Swagger / OpenAPI

## Features

### 1. User Authentication
- Candidate and Recruiter registration
- JWT authentication
- Role-based access control

### 2. Job Management
- Create and manage job postings
- View available jobs
- Job filtering and pagination

### 3. Application Management
- Apply for jobs
- Resume upload
- Track application status
- Application history

### 4. Interview Management
- Schedule interviews
- Reschedule interviews
- Cancel interviews
- Submit interview feedback

### 5. Dashboards
- Candidate dashboard
- Recruiter dashboard
- Application and interview statistics

## Project Structure

```text
HireTrack/
├── accounts/
├── applications/
├── interviews/
├── jobs/
├── hiretrack/
├── manage.py
├── requirements.txt
└── README.md
```

## Installation

1. Clone the repository:

```bash
git clone https://github.com/sanjeevaddala55/HireTrack.git
```

2. Navigate into the project:

```bash
cd HireTrack