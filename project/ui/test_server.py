"""
Test script to verify the Flask server is serving HTML correctly.
"""

import sys
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent.parent
if str(project_root) not in sys.path:
    sys.path.insert(0, str(project_root))

import requests
from ui.app import app

def test_server():
    """Test if server serves HTML correctly."""
    print("Testing Flask server...")
    print("=" * 60)
    
    with app.test_client() as client:
        # Test root route
        response = client.get('/')
        
        print(f"Status Code: {response.status_code}")
        print(f"Content-Type: {response.headers.get('Content-Type', 'Not set')}")
        print(f"Response Length: {len(response.data)} bytes")
        
        # Check if it's HTML
        content = response.data.decode('utf-8')
        is_html = content.strip().startswith('<!DOCTYPE html>')
        
        print(f"Is HTML: {is_html}")
        
        if is_html:
            print("\n[OK] Server is serving HTML correctly!")
            print(f"First 200 chars: {content[:200]}...")
        else:
            print("\n[FAIL] Server is NOT serving HTML correctly!")
            print(f"First 200 chars: {content[:200]}...")
        
        # Check for script tag
        has_script = '<script>' in content
        print(f"Has <script> tag: {has_script}")
        
        return is_html and has_script

if __name__ == '__main__':
    success = test_server()
    sys.exit(0 if success else 1)


