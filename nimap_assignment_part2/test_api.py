#!/usr/bin/env python
"""
API Test Script for Portfolio Management API
This script tests all the API endpoints to ensure they work correctly
"""

import requests
import json
import sys

BASE_URL = "http://127.0.0.1:8000"
API_BASE = f"{BASE_URL}/api"

class APITester:
    def __init__(self):
        self.session = requests.Session()
        self.client_id = None
        self.project_id = None
        
    def login(self, username, password):
        """Login to get session authentication"""
        login_url = f"{BASE_URL}/admin/login/"
        data = {
            'username': username,
            'password': password,
            'csrfmiddlewaretoken': self.get_csrf_token(login_url)
        }
        
        response = self.session.post(login_url, data=data)
        if response.status_code == 200:
            print("✅ Login successful")
            return True
        else:
            print("❌ Login failed")
            return False
    
    def get_csrf_token(self, url):
        """Get CSRF token from a page"""
        response = self.session.get(url)
        # Simple CSRF token extraction (in real scenario, use proper parsing)
        return "dummy_token"
    
    def test_create_client(self):
        """Test creating a new client"""
        print("\n🧪 Testing: Create Client")
        url = f"{API_BASE}/clients/"
        data = {"client_name": "Test Company"}
        
        response = self.session.post(url, json=data)
        if response.status_code == 201:
            client_data = response.json()
            self.client_id = client_data['id']
            print(f"✅ Client created successfully: {client_data}")
            return True
        else:
            print(f"❌ Failed to create client: {response.status_code} - {response.text}")
            return False
    
    def test_list_clients(self):
        """Test listing all clients"""
        print("\n🧪 Testing: List Clients")
        url = f"{API_BASE}/clients/"
        
        response = self.session.get(url)
        if response.status_code == 200:
            clients = response.json()
            print(f"✅ Clients retrieved successfully: {len(clients)} clients found")
            for client in clients:
                print(f"   - {client['client_name']} (ID: {client['id']})")
            return True
        else:
            print(f"❌ Failed to list clients: {response.status_code} - {response.text}")
            return False
    
    def test_get_client_detail(self):
        """Test getting client details"""
        if not self.client_id:
            print("❌ No client ID available for detail test")
            return False
            
        print("\n🧪 Testing: Get Client Detail")
        url = f"{API_BASE}/clients/{self.client_id}/"
        
        response = self.session.get(url)
        if response.status_code == 200:
            client_data = response.json()
            print(f"✅ Client details retrieved successfully: {client_data}")
            return True
        else:
            print(f"❌ Failed to get client details: {response.status_code} - {response.text}")
            return False
    
    def test_update_client(self):
        """Test updating a client"""
        if not self.client_id:
            print("❌ No client ID available for update test")
            return False
            
        print("\n🧪 Testing: Update Client")
        url = f"{API_BASE}/clients/{self.client_id}/"
        data = {"client_name": "Updated Test Company"}
        
        response = self.session.put(url, json=data)
        if response.status_code == 200:
            client_data = response.json()
            print(f"✅ Client updated successfully: {client_data}")
            return True
        else:
            print(f"❌ Failed to update client: {response.status_code} - {response.text}")
            return False
    
    def test_create_project(self):
        """Test creating a new project"""
        if not self.client_id:
            print("❌ No client ID available for project creation test")
            return False
            
        print("\n🧪 Testing: Create Project")
        url = f"{API_BASE}/clients/{self.client_id}/projects/"
        data = {
            "project_name": "Test Project",
            "users": [{"id": 1}]  # Assuming user with ID 1 exists
        }
        
        response = self.session.post(url, json=data)
        if response.status_code == 201:
            project_data = response.json()
            self.project_id = project_data['id']
            print(f"✅ Project created successfully: {project_data}")
            return True
        else:
            print(f"❌ Failed to create project: {response.status_code} - {response.text}")
            return False
    
    def test_get_user_projects(self):
        """Test getting user's assigned projects"""
        print("\n🧪 Testing: Get User Projects")
        url = f"{API_BASE}/projects/"
        
        response = self.session.get(url)
        if response.status_code == 200:
            projects = response.json()
            print(f"✅ User projects retrieved successfully: {len(projects)} projects found")
            for project in projects:
                print(f"   - {project['project_name']} (ID: {project['id']})")
            return True
        else:
            print(f"❌ Failed to get user projects: {response.status_code} - {response.text}")
            return False
    
    def test_delete_client(self):
        """Test deleting a client"""
        if not self.client_id:
            print("❌ No client ID available for delete test")
            return False
            
        print("\n🧪 Testing: Delete Client")
        url = f"{API_BASE}/clients/{self.client_id}/"
        
        response = self.session.delete(url)
        if response.status_code == 204:
            print("✅ Client deleted successfully")
            return True
        else:
            print(f"❌ Failed to delete client: {response.status_code} - {response.text}")
            return False
    
    def run_all_tests(self, username, password):
        """Run all API tests"""
        print("🚀 Starting API Tests...")
        
        # Login first
        if not self.login(username, password):
            print("❌ Cannot proceed without authentication")
            return
        
        # Run tests
        tests = [
            self.test_create_client,
            self.test_list_clients,
            self.test_get_client_detail,
            self.test_update_client,
            self.test_create_project,
            self.test_get_user_projects,
            self.test_delete_client
        ]
        
        passed = 0
        total = len(tests)
        
        for test in tests:
            try:
                if test():
                    passed += 1
            except Exception as e:
                print(f"❌ Test failed with exception: {e}")
        
        print(f"\n📊 Test Results: {passed}/{total} tests passed")
        
        if passed == total:
            print("🎉 All tests passed! API is working correctly.")
        else:
            print("⚠️  Some tests failed. Please check the API implementation.")

def main():
    """Main function to run the tests"""
    print("Portfolio Management API Test Suite")
    print("=" * 40)
    
    # Get credentials from user
    username = input("Enter admin username: ")
    password = input("Enter admin password: ")
    
    tester = APITester()
    tester.run_all_tests(username, password)

if __name__ == "__main__":
    main()
