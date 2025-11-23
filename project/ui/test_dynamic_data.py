"""
Test script for dynamic data testing.
Tests the API endpoints with various dynamic inputs.
"""

import sys
from pathlib import Path
import requests
import json

# Add project root to path
project_root = Path(__file__).parent.parent
if str(project_root) not in sys.path:
    sys.path.insert(0, str(project_root))

BASE_URL = "http://127.0.0.1:5000/api"


def test_init():
    """Test system initialization with dynamic data."""
    print("Testing system initialization...")
    
    test_cases = [
        {"num_senders": 2, "num_receivers": 3},
        {"num_senders": 5, "num_receivers": 10},
        {"num_senders": 1, "num_receivers": 1},
    ]
    
    for i, params in enumerate(test_cases, 1):
        print(f"  Test {i}: {params['num_senders']} senders, {params['num_receivers']} receivers")
        response = requests.post(f"{BASE_URL}/init", json=params)
        data = response.json()
        
        if data.get('success'):
            print(f"    ✓ Success: {len(data['senders'])} senders, {len(data['receivers'])} receivers")
        else:
            print(f"    ✗ Failed: {data.get('error', 'Unknown error')}")
    
    print()


def test_send_messages():
    """Test sending messages with dynamic data."""
    print("Testing message sending...")
    
    # Initialize first
    requests.post(f"{BASE_URL}/init", json={"num_senders": 2, "num_receivers": 3})
    
    messages = [
        {"sender_id": "s1", "receiver_id": "r1", "message": "Short message"},
        {"sender_id": "s1", "receiver_id": "r2", "message": "A" * 100},  # 100 chars
        {"sender_id": "s2", "receiver_id": "r1", "message": "A" * 1000},  # 1000 chars
    ]
    
    for i, msg in enumerate(messages, 1):
        print(f"  Test {i}: Sending {len(msg['message'])} char message")
        response = requests.post(f"{BASE_URL}/send_message", json=msg)
        data = response.json()
        
        if data.get('success'):
            print(f"    ✓ Success: Message ID {data['message_id'][:16]}..., Time: {data['encryption_time']}ms")
        else:
            print(f"    ✗ Failed: {data.get('error', 'Unknown error')}")
    
    print()


def test_benchmark():
    """Test dynamic benchmark with various parameters."""
    print("Testing dynamic benchmarks...")
    
    test_cases = [
        {"num_receivers": 10, "iterations": 2, "test_type": "key_gen"},
        {"num_receivers": 20, "iterations": 2, "test_type": "sender"},
        {"num_receivers": 30, "iterations": 2, "test_type": "receiver"},
        {"num_receivers": 10, "iterations": 2, "test_type": "all"},
    ]
    
    for i, params in enumerate(test_cases, 1):
        print(f"  Test {i}: {params['test_type']} with {params['num_receivers']} receivers, {params['iterations']} iterations")
        response = requests.post(f"{BASE_URL}/benchmark", json=params)
        data = response.json()
        
        if data.get('success'):
            results = data['results']
            print(f"    ✓ Success")
            if 'key_generation' in results:
                kg = results['key_generation']
                print(f"      Key Gen: SKGen={kg.get('SKGen', 0):.2f}ms, RKGen={kg.get('RKGen', 0):.2f}ms, JKGen={kg.get('JKGen', 0):.2f}ms")
            if 'sender_side' in results:
                print(f"      Sender: {results['sender_side']['avg_time_ms']}ms")
            if 'receiver_side' in results:
                print(f"      Receiver: {results['receiver_side']['avg_time_ms']}ms")
            if 'moderator_side' in results:
                print(f"      Moderator: {results['moderator_side']['avg_time_ms']}ms")
        else:
            print(f"    ✗ Failed: {data.get('error', 'Unknown error')}")
    
    print()


def test_status():
    """Test status endpoint."""
    print("Testing status endpoint...")
    response = requests.get(f"{BASE_URL}/status")
    data = response.json()
    
    if data.get('success'):
        status = data['status']
        print(f"  ✓ Success:")
        print(f"    Certificates: {status['ca']['certificates_issued']}")
        print(f"    Messages: {status['cloud_server']['total_messages']}")
        print(f"    Pending: {status['cloud_server']['pending_moderation']}")
        print(f"    Approved: {status['cloud_server']['approved']}")
    else:
        print(f"  ✗ Failed: {data.get('error', 'Unknown error')}")
    print()


def main():
    """Run all tests."""
    print("=" * 60)
    print("Dynamic Data Testing for FBME API")
    print("=" * 60)
    print()
    print("NOTE: Make sure the Flask server is running!")
    print("Start it with: python ui/app.py")
    print()
    
    try:
        # Check if server is running
        response = requests.get(f"{BASE_URL}/status", timeout=2)
        print("Server is running. Starting tests...")
        print()
    except requests.exceptions.RequestException:
        print("ERROR: Cannot connect to server at http://127.0.0.1:5000")
        print("Please start the server first with: python ui/app.py")
        return
    
    test_init()
    test_send_messages()
    test_status()
    test_benchmark()
    
    print("=" * 60)
    print("Testing complete!")
    print("=" * 60)


if __name__ == '__main__':
    try:
        import requests
    except ImportError:
        print("ERROR: requests library is required.")
        print("Install with: pip install requests")
        sys.exit(1)
    
    main()


