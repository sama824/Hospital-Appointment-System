 MedFlow – Hospital Management System

Project Overview

MedFlow is a hospital management system built to manage patients, doctors, assistants, departments, medical histories, and appointments through a RESTful API.

The system provides role-based access for different users and allows patients to manage their profiles and appointments, while doctors can access and manage patient medical histories. Administrators are responsible for managing departments and creating doctor and assistant accounts.

Intended Users

- Patients – register, log in, manage their profile, view their medical history, and manage appointments.
- Doctors – access patient information and create or update medical histories.
- Assistants – access appointments related to their assigned doctors.
- Administrators – manage departments and create doctor and assistant accounts.

---

Main Features

Authentication & User Management

- Patient registration.
- Doctor registration by administrators.
- Assistant registration by administrators.
- JWT-based authentication.
- JWT token refresh.
- Role-based access control.
- Profile retrieval.
- Profile update.
- Profile deletion.
- Password change.

Department Management

- Create, retrieve, update, and delete departments.
- Search departments by name.
- Administrators can manage departments.
- Authenticated users can view departments.

Medical History

- Manage patient medical histories.
- Add history entries to medical histories.
- Patients can access their own medical histories.
- Doctors can access patient medical histories.
- Doctors can create and update medical histories.

General History

- Administrators can manage general history questions.
- Patients can provide answers to general history questions.

Appointment Management

- Patients can create appointments.
- Patients can view their appointments.
- Patients can cancel appointments.
- Appointment queue numbers are generated automatically.
- Prevents duplicate appointments with the same doctor on the same date.
- Assistants can access appointments related to their assigned doctors.

Doctor & Patient Management

- Search patients by username.
- Search doctors by username or department.
- Retrieve doctor details.
- Search assistants by username or department.

---

Technologies Used

- Python 3.14+
- Django 6.1.1
- Django REST Framework 3.18.1
- Django REST Framework Simple JWT
- django-filter
- Pillow
- SQLite 
- uv
- Apidog for API testing and documentation

---

Project Structure

Hospital_system/
│
├── medflow/
│   ├── hospital/
│   │   ├── migrations/
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── views.py
│   │   ├── permissions.py
│   │   └── urls.py
│   │
│   ├── users/
│   │   ├── migrations/
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── views.py
│   │   ├── permissions.py
│   │   └── urls.py
│   │
│   ├── medflow/
│   │   ├── settings.py
│   │   ├── urls.py
│   │   ├── asgi.py
│   │   └── wsgi.py
│   │
│   └── manage.py
│
├── pyproject.toml
├── uv.lock
└── README.md

---

Installation

1. Clone the Repository

Clone the repository and move into the project directory:

git clone <YOUR_GITHUB_REPOSITORY_URL>
cd Hospital_system

2. Install Dependencies

This project uses "uv" for Python dependency management.

Install the project dependencies with:

uv sync

3. Database Configuration

The project uses SQLite as its default database, so no external database server or database credentials are required.

The SQLite database file is created and managed by Django.

4. Django Configuration

The project uses Django's "SECRET_KEY" for cryptographic signing and authentication-related security.

The development configuration uses:

DEBUG = True

For production deployment, "DEBUG" should be disabled and the "SECRET_KEY" should be replaced with a secure value that is not exposed in the source code or committed to the repository.

5. Apply Migrations

Move into the directory containing "manage.py":

cd medflow

Apply the database migrations:

uv run manage.py migrate

6. Create a Superuser

Create a Django superuser to access the Django administration interface:

uv run manage.py createsuperuser

Follow the prompts to create the administrator account.

7. Run the Development Server

Start the Django development server:

uv run manage.py runserver

The API will be available at:

http://127.0.0.1:8000/

8. Authentication

The API uses JWT (JSON Web Token) authentication.

Users can obtain an access token by sending their login credentials to:

POST /users/login/

The returned access token should be included in the "Authorization" header when accessing protected endpoints:

Authorization: Bearer <access_token>

A refresh token can be used to obtain a new access token when the current access token expires.

9. API Structure

The main API endpoints are organized under the following URL prefixes:

/users/
/hospital/

The "users" endpoints handle user registration, authentication, profiles, and user-related operations.

The "hospital" endpoints handle departments, medical histories, history questions and answers, and other hospital-related functionality.

10. Media Files

The project supports profile picture uploads for users.

Uploaded media files are stored in the project's "media/" directory and are served through:

/media/

Environment Variables

The current development version uses SQLite and does not require database environment variables such as "DB_NAME", "DB_USER", "DB_PASSWORD", "DB_HOST", or "DB_PORT".

The Django "SECRET_KEY" is configured in the project settings. It should be kept private and must not be exposed or committed to a public repository.

For production deployment, sensitive configuration values should be provided through environment variables or another secure configuration mechanism.

---

Running the Project Locally

From the directory containing "manage.py":

uv run manage.py migrate

Then start the development server:

uv run manage.py runserver

The main API routes are:

/users/
/hospital/
/admin/

Examples:

/users/register/
/users/login/
/users/token/refresh/
/users/profile/
/hospital/department/
/hospital/medical_history/
/hospital/appointments/

---

Authentication

The API uses JWT authentication.

After logging in, the API returns an access token and a refresh token.

The access token should be included in authenticated requests using:

Authorization: Bearer <access_token>

When the access token expires, the refresh endpoint can be used to obtain a new access token.

POST /users/token/refresh/

---

API Documentation

The API was tested and documented using Apidog.

Apidog Documentation:

[Add your Apidog shared documentation link here]

---

Database / ERD

The system uses Django Models to design and manage the database entities and their relationships.

Main entities include:

- User
- Patient
- Doctor
- Assistant
- Department
- GeneralHistoryQuestion
- GeneralHistoryAnswer
- MedicalHistory
- HistoryEntry
- Appointment

ERD / Lucidchart

[Add your final ERD/Lucidchart link here]

---

API Base URL

http://127.0.0.1:8000/

Main API Sections

Section| Endpoint
Authentication & Users| "/users/"
Departments| "/hospital/department/"
General History| "/hospital/general_history/"
Medical History| "/hospital/medical_history/"
History Entries| "/hospital/entries/"
Appointments| "/hospital/appointments/"
Django Admin| "/admin/"