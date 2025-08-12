#!/usr/bin/env python3
"""
Simple script to test if the Flask backend is running and accessible.
"""

import requests
import sys

def test_backend():
    """Test if the Flask backend is running"""
    try:
        # Test health endpoint
        response = requests.get('http://localhost:5000/health', timeout=5)
        if response.status_code == 200:
            print("✅ Flask backend is running and accessible!")
            print(f"Response: {response.json()}")
            return True
        else:
            print(f"❌ Backend responded with status code: {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to Flask backend at http://localhost:5000")
        print("   Make sure the backend is running with: python app.py")
        return False
    except requests.exceptions.Timeout:
        print("❌ Connection to backend timed out")
        return False
    except Exception as e:
        print(f"❌ Error testing backend: {e}")
        return False

if __name__ == "__main__":
    print("Testing Flask backend connection...")
    success = test_backend()
    sys.exit(0 if success else 1)

