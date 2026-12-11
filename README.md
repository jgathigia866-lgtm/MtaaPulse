# MtaaPulse – Community Issue Reporting and Tracking System

## 1. Project Overview

MtaaPulse is a web-based community issue reporting and tracking system developed using Python and Django. It enables residents to report problems affecting their communities and follow the progress of their complaints.

The platform helps improve communication between residents and responsible administrative staff by providing a structured way to submit, review, assign and track community issues.

## 2. Problem Statement

Community issues such as damaged roads, poor waste management, water shortages, broken streetlights and drainage problems can go unreported or remain unresolved due to limited communication and follow-up mechanisms.

MtaaPulse provides a centralised platform where residents can report these issues and monitor their progress.

## 3. Objectives

- Provide residents with an accessible platform for reporting community issues.
- Enable administrative staff to review and manage submitted complaints.
- Improve accountability through complaint status tracking.
- Automatically assign complaints to relevant departments.
- Support location identification through geocoding.
- Provide API endpoints for accessing complaint and department information.

## 4. Key Features

### Resident Features
- User registration and login.
- Submit community complaints.
- Select complaint categories and provide location details.
- Upload supporting images.
- Receive a unique complaint reference code.
- View submitted complaints.
- Track complaint progress through four stages.
- View status updates and administrative notes.

### Administrative Features
- View and manage submitted complaints.
- Search and filter complaints.
- Filter complaints by category and department.
- Update complaint statuses.
- Add notes to status updates.
- View complaint details and responsible departments.

### Dashboard
- View total complaints.
- View pending, under-review, in-progress and resolved complaints.
- View recent reports.
- Display reported issues on a map.

### REST API
- Retrieve complaint records.
- Retrieve individual complaint details.
- Retrieve department information.
- Restrict complaint access according to user permissions.

## 5. Complaint Categories

- Roads and Transport
- Garbage Collection
- Water Shortage
- Streetlights
- Drainage and Sewage
- Other

## 6. Complaint Statuses

1. Pending
2. Under Review
3. In Progress
4. Resolved

## 7. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django | Web application framework |
| Django REST Framework | REST API development |
| SQLite | Database |
| HTML | Web page structure |
| CSS | Styling |
| Bootstrap | Responsive interface |
| JavaScript | Interactive functionality |
| Google Maps JavaScript API | Map visualisation |
| OpenStreetMap Nominatim | Location geocoding |
| Pillow | Image handling |
| Requests | External API communication |

## 8. Project Structure

```text
MtaaPulse/
├── accounts/
│   ├── migrations/
│   ├── templates/
│   │   └── accounts/
│   ├── admin.py
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
├── complaints/
│   ├── migrations/
│   ├── templates/
│   │   └── complaints/
│   ├── admin.py
│   ├── forms.py
│   ├── geocoding.py
│   ├── models.py
│   ├── serializers.py
│   ├── urls.py
│   └── views.py
├── dashboard/
│   ├── templates/
│   │   └── dashboard/
│   ├── urls.py
│   └── views.py
├── mtaapulse/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
├── manage.py
├── requirements.txt
├── .gitignore
└── README.md
```

## 9. Installation and Setup

### Prerequisites
- Python 3.10 or later.
- pip.
- Git (optional).

### Step 1: Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
cd MtaaPulse
```

### Step 2: Create a virtual environment

```bash
python -m venv venv
```

### Step 3: Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 4: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Apply database migrations

```bash
python manage.py migrate
```

### Step 6: Create an administrator account

```bash
python manage.py createsuperuser
```

Follow the prompts to create your account.

### Step 7: Start the development server

```bash
python manage.py runserver
```

Open the application in your browser:

```text
http://127.0.0.1:8000/
```

## 10. API Endpoints

| Endpoint | Description |
|---|---|
| `/complaints/api/reports/` | Retrieve complaint records |
| `/complaints/api/reports/<id>/` | Retrieve an individual complaint |
| `/complaints/api/departments/` | Retrieve department information |

Complaint API endpoints require authentication. Staff can access all complaints, while residents can access only their own complaint records. The department endpoint is publicly accessible.

## 11. Third-Party Integrations

**OpenStreetMap Nominatim:** Used to convert submitted location descriptions into geographical coordinates.

**Google Maps JavaScript API:** Used to display reported community issues on an interactive map.

## 12. Security and Access Control

- User authentication is required for complaint management.
- Staff-only access to administrative complaint management.
- Residents can only access their own complaint records.
- API permissions restrict access to complaint data.
- Uploaded images are validated for file type and size.

## 13. Project Status

The core application features have been implemented and tested locally, including the complaint submission, administrative management, status tracking and REST API workflows.

Deployment and production configuration are separate next steps.

## 14. Future Improvements

- Email and SMS notifications.
- Integration with additional county service systems.
- Advanced analytics and reporting.
- Improved mobile experience.
- Deployment to a production hosting environment.

## 15. Author

Developed as a web development capstone project under the eMobilis training programme.
