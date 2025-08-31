# Django Portfolio Management API

A Django REST API project for managing clients, projects, and user assignments as per the Nimap Infotech machine test requirements.

## Features

- **User Management**: Django's built-in user system with admin interface
- **Client Management**: CRUD operations for clients
- **Project Management**: Create projects and assign users
- **User-Project Assignment**: Many-to-many relationship between users and projects
- **RESTful API**: Complete REST API with proper authentication

## Database Design

### Entities and Relationships

1. **User** (Django's built-in User model)
   - Primary key: id
   - Fields: username, email, first_name, last_name, etc.

2. **Client**
   - Primary key: id
   - Fields: client_name, created_at, updated_at, created_by (FK to User)

3. **Project**
   - Primary key: id
   - Fields: project_name, client (FK to Client), created_at, updated_at, created_by (FK to User)
   - Many-to-many relationship with User (users can be assigned to multiple projects)

### Relationships
- A client can have many projects (One-to-Many)
- A project can be assigned to many users (Many-to-Many)
- A user can be assigned to many projects (Many-to-Many)

## Prerequisites

- Python 3.8+
- PostgreSQL 12+
- pip (Python package installer)

## Installation and Setup

### 1. Clone the Repository
```bash
git clone <repository-url>
cd My_Portfolio
```

### 2. Create Virtual Environment
```bash
python -m venv venv
# On Windows
venv\Scripts\activate
# On macOS/Linux
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Database Setup

#### Install PostgreSQL
- Download and install PostgreSQL from https://www.postgresql.org/download/
- Create a database named `portfolio_db`
- Update database credentials in `portfolio_project/settings.py` if needed

#### Create Database
```sql
-- Connect to PostgreSQL as superuser
CREATE DATABASE portfolio_db;
CREATE USER portfolio_user WITH PASSWORD 'your_password';
GRANT ALL PRIVILEGES ON DATABASE portfolio_db TO portfolio_user;
```

#### Update Database Settings
Edit `portfolio_project/settings.py` and update the database configuration:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'portfolio_db',
        'USER': 'portfolio_user',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

### 5. Run Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Create Superuser
```bash
python manage.py createsuperuser
```

### 7. Run the Server
```bash
python manage.py runserver
```

The API will be available at `http://127.0.0.1:8000/`

## API Endpoints

### Authentication
All endpoints require authentication. Use Django's session authentication or basic authentication.

### Client Endpoints

#### 1. List All Clients
```
GET /api/clients/
```
**Response:**
```json
[
    {
        "id": 1,
        "client_name": "Nimap",
        "created_at": "2019-12-24T11:03:55.931739+05:30",
        "created_by": "Rohit"
    },
    {
        "id": 2,
        "client_name": "Infotech",
        "created_at": "2019-12-24T11:03:55.931739+05:30",
        "created_by": "Rohit"
    }
]
```

#### 2. Create New Client
```
POST /api/clients/
```
**Request Body:**
```json
{
    "client_name": "company A"
}
```
**Response:**
```json
{
    "id": 3,
    "client_name": "company A",
    "created_at": "2019-12-24T11:03:55.931739+05:30",
    "created_by": "Rohit"
}
```

#### 3. Retrieve Client Details
```
GET /api/clients/{id}/
```
**Response:**
```json
{
    "id": 2,
    "client_name": "Infotech",
    "projects": [
        {
            "id": 1,
            "project_name": "project A"
        }
    ],
    "created_at": "2019-12-24T11:03:55.931739+05:30",
    "created_by": "Rohit",
    "updated_at": "2019-12-24T11:03:55.931739+05:30"
}
```

#### 4. Update Client
```
PUT/PATCH /api/clients/{id}/
```
**Request Body:**
```json
{
    "client_name": "company A"
}
```
**Response:**
```json
{
    "id": 3,
    "client_name": "company A",
    "created_at": "2019-12-24T11:03:55.931739+05:30",
    "created_by": "Rohit",
    "updated_at": "2019-12-24T11:03:55.931739+05:30"
}
```

#### 5. Delete Client
```
DELETE /api/clients/{id}/
```
**Response:** Status 204 (No Content)

### Project Endpoints

#### 1. Create New Project
```
POST /api/clients/{client_id}/projects/
```
**Request Body:**
```json
{
    "project_name": "Project A",
    "users": [
        {
            "id": 1,
            "name": "Rohit"
        }
    ]
}
```
**Response:**
```json
{
    "id": 3,
    "project_name": "Project A",
    "client": "Nimap",
    "users": [
        {
            "id": 1,
            "name": "Rohit"
        }
    ],
    "created_at": "2019-12-24T11:03:55.931739+05:30",
    "created_by": "Ganesh"
}
```

#### 2. Get User's Assigned Projects
```
GET /api/projects/
```
**Response:**
```json
[
    {
        "id": 1,
        "project_name": "Project A",
        "created_at": "2019-12-24T11:03:55.931739+05:30",
        "created_by": "Ganesh"
    }
]
```

## Admin Interface

Access the Django admin interface at `http://127.0.0.1:8000/admin/`

- Use the superuser credentials created in step 6
- Manage users, clients, and projects through the admin interface
- Create and assign users to projects

## Testing the API

### Using curl

#### 1. Login (Session Authentication)
```bash
curl -c cookies.txt -X POST http://127.0.0.1:8000/admin/login/ \
  -d "username=your_username&password=your_password"
```

#### 2. Create a Client
```bash
curl -b cookies.txt -X POST http://127.0.0.1:8000/api/clients/ \
  -H "Content-Type: application/json" \
  -d '{"client_name": "Test Company"}'
```

#### 3. List Clients
```bash
curl -b cookies.txt http://127.0.0.1:8000/api/clients/
```

#### 4. Create a Project
```bash
curl -b cookies.txt -X POST http://127.0.0.1:8000/api/clients/1/projects/ \
  -H "Content-Type: application/json" \
  -d '{"project_name": "Test Project", "users": [{"id": 1}]}'
```

#### 5. Get User Projects
```bash
curl -b cookies.txt http://127.0.0.1:8000/api/projects/
```

### Using Postman

1. Import the collection (if available)
2. Set up authentication (Basic Auth or Session)
3. Test all endpoints with the provided examples

## Project Structure

```
My_Portfolio/
├── portfolio_project/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── api/
│   ├── __init__.py
│   ├── admin.py
│   ├── models.py
│   ├── serializers.py
│   ├── urls.py
│   └── views.py
├── requirements.txt
├── manage.py
└── README.md
```

## Key Features Implemented

1. ✅ User registration and management (Django admin)
2. ✅ Client CRUD operations
3. ✅ Project creation with user assignment
4. ✅ Many-to-many relationship between users and projects
5. ✅ RESTful API design
6. ✅ Proper authentication and permissions
7. ✅ PostgreSQL database integration
8. ✅ Comprehensive API documentation

## Notes

- All API endpoints require authentication
- Users can only see projects they are assigned to
- Client details show only projects assigned to the current user
- Proper HTTP status codes are returned for all operations
- The system follows Django REST Framework best practices

## Troubleshooting

### Database Connection Issues
- Ensure PostgreSQL is running
- Check database credentials in settings.py
- Verify database exists and user has proper permissions

### Authentication Issues
- Ensure you're logged in via admin interface or using proper authentication headers
- Check that the user account exists and is active

### Migration Issues
- Run `python manage.py makemigrations` before `python manage.py migrate`
- If issues persist, delete migration files and recreate them

## Contact

For any issues or questions, please contact the development team.
