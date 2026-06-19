# Agency Management SaaS Backend

A production-ready, scalable RESTful backend system for an Agency Management SaaS application. Built with Python and Django REST Framework (DRF), this project is structured from the ground up to strictly follow Clean Architecture and professional software engineering standards.

## Core Technical Stack
- **Language:** Python 3.x
- **Framework:** Django
- **API Development:** Django REST Framework (DRF)
- **Database:** SQLite3 (Development default)
- **Architecture:** Configured for Clean Architecture decoupling

## Current Implementation Status
The project infrastructure and core foundational modules have been successfully initialized:

1. **Isolated Environment Configuration:** Set up a dedicated Python virtual environment (`venv`) to ensure dependency isolation and reproducible builds across different development machines.
2. **Core Project Architecture (`config/`):** Initialized the root Django configuration package explicitly as `config` to decouple general framework settings from upcoming functional application modules.
3. **Dependency Specification:** Established `requirements.txt` locking down precise ecosystem versions for Django and DRF to avoid version mismatches.
4. **Version Control Isolation:** Configured an optimized `.gitignore` file to safeguard environment variables (`.env`), local databases (`db.sqlite3`), and internal runtime caches from entering version control.
5. **Custom User Model & RBAC (`accounts/`):** Implemented a custom User model extending Django's `AbstractUser` to support Role-Based Access Control (RBAC). Configured predefined domain roles (`SUPER_ADMIN`, `COMPANY_ADMIN`, `MANAGER`, `CLIENT`), integrated the custom model into `settings.py`, and registered it within the Django Admin suite for structural governance.

## Project Directory Structure
```text
agency_manager_backend/
│
├── accounts/                # User management and RBAC application
│   ├── migrations/          # Database migration files
│   ├── __init__.py
│   ├── admin.py             # Custom user admin panel registration
│   ├── apps.py
│   ├── models.py            # Custom User model with Role choices
│   ├── tests.py
│   └── views.py
│
├── config/                  # Core project configuration directory
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py          # Global framework settings (AUTH_USER_MODEL configured)
│   ├── urls.py              # Root URL routing
│   └── wsgi.py
│
├── venv/                    # Local Python virtual environment (ignored by Git)
├── manage.py                # Django administrative management script
├── requirements.txt         # Project dependency footprint
└── README.md                # Project documentation and setup guide
```

## Local Setup & Installation Guide

Follow these steps to set up and execute the backend system locally on your machine:

### 1. Prerequisites
Ensure you have Python 3.x installed on your operating system.

### 2. Environment Activation
Navigate to the project root directory and activate the isolated virtual environment:

- **Linux / macOS:**
  ```bash
  source venv/bin/activate
  ```
- **Windows (Command Prompt):**
  ```cmd
  venv\Scripts\activate
  ```

### 3. Install Core Dependencies
Install the required system packages locked inside the requirements file:
```bash
pip install -r requirements.txt
```

### 4. Database Migrations
Apply the initial migrations to set up your custom user tables in the local database:
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Execute Local Development Server
Launch the lightweight local development server to test infrastructure status:
```bash
python manage.py runserver
```
Once initialized successfully, the API infrastructure will be locally accessible at `http://127.0.0.1:8000/`.