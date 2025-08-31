# Quick Setup Guide

## Prerequisites
- Python 3.8+
- PostgreSQL 12+
- pip

## Step-by-Step Setup

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Database Setup
```bash
# Create PostgreSQL database
createdb portfolio_db

# Or using psql:
psql -U postgres
CREATE DATABASE portfolio_db;
\q
```

### 3. Run Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 4. Create Superuser
```bash
python manage.py createsuperuser
```

### 5. Run Server
```bash
python manage.py runserver
```

### 6. Test API
```bash
python test_api.py
```

## Quick Test with curl

### Login (get session)
```bash
curl -c cookies.txt -X POST http://127.0.0.1:8000/admin/login/ \
  -d "username=your_username&password=your_password"
```

### Create Client
```bash
curl -b cookies.txt -X POST http://127.0.0.1:8000/api/clients/ \
  -H "Content-Type: application/json" \
  -d '{"client_name": "Test Company"}'
```

### List Clients
```bash
curl -b cookies.txt http://127.0.0.1:8000/api/clients/
```

### Create Project
```bash
curl -b cookies.txt -X POST http://127.0.0.1:8000/api/clients/1/projects/ \
  -H "Content-Type: application/json" \
  -d '{"project_name": "Test Project", "users": [{"id": 1}]}'
```

### Get User Projects
```bash
curl -b cookies.txt http://127.0.0.1:8000/api/projects/
```

## API Endpoints Summary

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/clients/` | List all clients |
| POST | `/api/clients/` | Create new client |
| GET | `/api/clients/{id}/` | Get client details |
| PUT/PATCH | `/api/clients/{id}/` | Update client |
| DELETE | `/api/clients/{id}/` | Delete client |
| POST | `/api/clients/{id}/projects/` | Create project for client |
| GET | `/api/projects/` | Get user's assigned projects |

## Admin Interface
Access at: http://127.0.0.1:8000/admin/
