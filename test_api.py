#!/usr/bin/env python3
"""
Simple test script to demonstrate the Flask API functionality.
Run this after starting the Flask application.
"""

import requests
import json

# API base URL
BASE_URL = "http://localhost:5000"

def test_health_check():
    """Test the health check endpoint"""
    print("Testing health check...")
    response = requests.get(f"{BASE_URL}/health")
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")
    print()

def test_register():
    """Test user registration"""
    print("Testing user registration...")
    user_data = {
        "email": "test@example.com",
        "password": "password123",
        "name": "Test User"
    }
    
    response = requests.post(
        f"{BASE_URL}/api/auth/register",
        json=user_data,
        headers={"Content-Type": "application/json"}
    )
    
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")
    
    if response.status_code == 201:
        return response.json().get("token")
    return None

def test_login():
    """Test user login"""
    print("Testing user login...")
    login_data = {
        "email": "test@example.com",
        "password": "password123"
    }
    
    response = requests.post(
        f"{BASE_URL}/api/auth/login",
        json=login_data,
        headers={"Content-Type": "application/json"}
    )
    
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")
    
    if response.status_code == 200:
        return response.json().get("token")
    return None

def test_get_user(token):
    """Test getting user profile with token"""
    print("Testing get user profile...")
    
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }
    
    response = requests.get(f"{BASE_URL}/api/auth/user", headers=headers)
    
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")
    print()

def test_verify_token(token):
    """Test token verification"""
    print("Testing token verification...")
    
    verify_data = {"token": token}
    
    response = requests.post(
        f"{BASE_URL}/api/auth/verify",
        json=verify_data,
        headers={"Content-Type": "application/json"}
    )
    
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")
    print()

def test_invalid_token():
    """Test with invalid token"""
    print("Testing with invalid token...")
    
    headers = {
        "Authorization": "Bearer invalid_token_here",
        "Content-Type": "application/json"
    }
    
    response = requests.get(f"{BASE_URL}/api/auth/user", headers=headers)
    
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")
    print()

def main():
    """Run all tests"""
    print("=" * 50)
    print("Flask API Test Suite")
    print("=" * 50)
    print()
    
    # Test health check
    test_health_check()
    
    # Test registration
    token = test_register()
    print()
    
    if token:
        # Test login
        login_token = test_login()
        print()
        
        # Test get user with registration token
        test_get_user(token)
        
        # Test token verification
        test_verify_token(token)
        
        # Test with invalid token
        test_invalid_token()
    else:
        print("Registration failed, skipping other tests.")
    
    print("=" * 50)
    print("Test suite completed!")
    print("=" * 50)

if __name__ == "__main__":
    main()



