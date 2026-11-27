MedFlow – Hospital Management System

A Backend REST API built with Python, Django, and Django REST Framework to manage hospital operations, including patients, doctors, assistants, departments, medical histories, and appointments.

Features

- Authentication: JWT authentication, token refresh, and role-based access control.
- User Management: Patient registration, profile management, and administrator-managed doctor and assistant accounts.
- Department Management: Create, update, delete, search, and retrieve departments.
- Medical History: Manage patient medical records and history entries.
- General History: Manage medical history questions and patient answers.
- Appointments: Book and cancel appointments, automatic queue numbers, and duplicate booking prevention.
- Search: Search for doctors, patients, and assistants.

User Roles

- Patient: Manage profile, view medical history, and book appointments.
- Doctor: Access patient information and manage medical histories.
- Assistant: Access appointments assigned to their doctors.
- Admin: Manage departments and create doctor and assistant accounts.

Technologies

- Python 3.14+
- Django 6.1.1
- Django REST Framework 3.18.1
- Simple JWT
- django-filter
- SQLite
- Pillow
- uv
- Apidog (API Testing & Documentation)

Installation

1. Clone the repository

git clone YOUR_REPOSITORY_URL
cd Hospital_system

2. Install dependencies

uv sync

3. Navigate to the Django project directory

cd medflow

4. Apply migrations

uv run python manage.py migrate

5. Create an administrator account

uv run python manage.py createsuperuser

6. Start the server

uv run python manage.py runserver

The API will be available at:

"http://127.0.0.1:8000/"

Main API Endpoints

Section| Endpoint
Users & Authentication| "/users/"
Departments| "/hospital/department/"
General History| "/hospital/general_history/"
Medical History| "/hospital/medical_history/"
History Entries| "/hospital/entries/"
Appointments| "/hospital/appointments/"
Django Admin| "/admin/"

API Documentation

API testing and documentation were handled using Apidog.

[ 6t5qw4jr4t.apidog.io ]

Database Design

The database was designed using Django Models.

[https://lucid.app/lucidchart/926fda20-cf37-4a1d-b20b-9b317f33a98c/edit?invitationId=inv_a6cc869c-0477-40a1-85ee-806bbd519d6a]

---

Project Type: Backend REST API
