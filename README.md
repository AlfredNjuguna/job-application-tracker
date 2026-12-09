# Job Application Tracker

A Django-powered web application for managing and tracking job applications in one convenient place.

The application helps users organize their job search, monitor application progress and keep track of opportunities.

## Features

- **Application Management:** Add, edit and delete job applications.
- **Application Status:** Track applications as Applied, Interview, Rejected or Offered.
- **Search:** Search applications by company name or job title.
- **Status Filtering:** Filter applications according to their current status.
- **Dashboard Statistics:** View the total number of applications and a breakdown by status.
- **Pagination:** Navigate through applications in manageable pages.

## Technologies Used

- Python
- Django
- HTML5
- CSS3
- Bootstrap 5
- SQLite
- Git & GitHub

## Screenshots

### Dashboard
![Dashboard](screenshots/dashboard.png)

### Add Application
![Add Application](screenshots/add-application.png)

### Edit Application
![Edit Application](screenshots/edit-application.png)

### Search and Filter
![Search and Filter](screenshots/search-filter.png)

## Project Structure

```text
job_tracker/
│
├── applications/
│   ├── migrations/
│   ├── templates/
│   │   └── applications/
│   ├── admin.py
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── manage.py
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/AlfredNjuguna/job-application-tracker.git
```

### 2. Navigate into the project directory

```bash
cd job-application-tracker
```

### 3. Create a virtual environment

```bash
python -m venv job_env
```

### 4. Activate the virtual environment

Windows PowerShell:

```powershell
job_env\Scripts\Activate.ps1
```

### 5. Install Django

```bash
pip install django
```

### 6. Apply database migrations

```bash
python manage.py migrate
```

### 7. Start the development server

```bash
python manage.py runserver
```

Open your browser and visit:

http://127.0.0.1:8000/

## Future Improvements

- User authentication and personalized dashboards.
- Application deadlines and reminders.
- Data visualization and reporting.
- Export application records.

## Author

**Alfred Njuguna**

GitHub: https://github.com/AlfredNjuguna