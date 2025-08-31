#!/usr/bin/env python
"""
Database setup script for the Portfolio Management API
Run this script to create the database and initial data
"""

import os
import sys
import django
from django.core.management import execute_from_command_line

def setup_database():
    """Setup database and create initial data"""
    
    # Set Django settings
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'portfolio_project.settings')
    django.setup()
    
    print("Setting up database...")
    
    # Make migrations
    print("Creating migrations...")
    execute_from_command_line(['manage.py', 'makemigrations'])
    
    # Apply migrations
    print("Applying migrations...")
    execute_from_command_line(['manage.py', 'migrate'])
    
    print("Database setup completed!")
    print("\nNext steps:")
    print("1. Create a superuser: python manage.py createsuperuser")
    print("2. Run the server: python manage.py runserver")
    print("3. Access admin at: http://127.0.0.1:8000/admin/")

if __name__ == '__main__':
    setup_database()
