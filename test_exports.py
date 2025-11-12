#!/usr/bin/env python3
"""
Test export functionality - tests HTML, CSV exports
"""
import requests
import json
from datetime import datetime

BASE_URL = "http://127.0.0.1:5001"

def login():
    """Login and get session cookie"""
    response = requests.post(
        f"{BASE_URL}/login",
        json={"username": "hcionlyhuman", "password": "hsab2025"}
    )
    if response.status_code == 200:
        print("✅ Login successful")
        return response.cookies
    else:
        print("❌ Login failed")
        return None

def test_session_creation(cookies):
    """Test creating a session"""
    response = requests.post(
        f"{BASE_URL}/session/create",
        json={"name": "Test Export Session"},
        cookies=cookies
    )
    if response.status_code == 200:
        session_id = response.json()['session_id']
        print(f"✅ Session created: {session_id}")
        return session_id
    else:
        print("❌ Session creation failed")
        return None

def test_pre_survey(session_id, cookies):
    """Submit pre-survey"""
    response = requests.post(
        f"{BASE_URL}/session/{session_id}/pre-survey",
        json={
            "mood": "3",
            "anxiety_level": "7",
            "stress_level": "8",
            "motivation": "5",
            "concerns": "Test concerns about work stress"
        },
        cookies=cookies
    )
    if response.status_code == 200:
        print(f"✅ Pre-survey submitted")
        return True
    else:
        print(f"❌ Pre-survey failed: {response.text}")
        return False

def test_chat(session_id, cookies):
    """Send test messages"""
    messages = [
        "I'm feeling very stressed about my upcoming presentation.",
        "I don't think I can handle all this pressure.",
        "Thank you for listening to me."
    ]
    
    for msg in messages:
        response = requests.post(
            f"{BASE_URL}/chat/{session_id}",
            json={"message": msg},
            cookies=cookies
        )
        if response.status_code == 200:
            print(f"✅ Message sent and response received")
        else:
            print(f"❌ Chat failed: {response.text}")
            return False
    return True

def test_post_survey(session_id, cookies):
    """Submit post-survey"""
    response = requests.post(
        f"{BASE_URL}/session/{session_id}/post-survey",
        json={
            "mood_after": "4",
            "anxiety_level_after": "5",
            "stress_level_after": "6",
            "helpfulness": "8",
            "satisfaction": "8",
            "would_recommend": "yes",
            "feedback": "This was very helpful!"
        },
        cookies=cookies
    )
    if response.status_code == 200:
        print(f"✅ Post-survey submitted")
        return True
    else:
        print(f"❌ Post-survey failed: {response.text}")
        return False

def test_html_export(session_id, cookies):
    """Test HTML export"""
    response = requests.get(
        f"{BASE_URL}/session/{session_id}/export",
        cookies=cookies
    )
    if response.status_code == 200 and 'text/html' in response.headers.get('Content-Type', ''):
        print(f"✅ HTML export works (size: {len(response.content)} bytes)")
        return True
    else:
        print(f"❌ HTML export failed: {response.status_code}")
        return False

def test_csv_session_export(session_id, cookies):
    """Test CSV session export"""
    response = requests.get(
        f"{BASE_URL}/export/csv/session/{session_id}",
        cookies=cookies
    )
    if response.status_code == 200 and 'text/csv' in response.headers.get('Content-Type', ''):
        lines = response.text.split('\n')
        print(f"✅ CSV session export works ({len(lines)} lines)")
        print(f"   Headers: {lines[0][:100]}...")
        return True
    else:
        print(f"❌ CSV session export failed: {response.status_code}")
        return False

def test_csv_all_sessions_export(cookies):
    """Test CSV all sessions export"""
    response = requests.get(
        f"{BASE_URL}/export/csv/all-sessions",
        cookies=cookies
    )
    if response.status_code == 200 and 'text/csv' in response.headers.get('Content-Type', ''):
        lines = response.text.split('\n')
        print(f"✅ CSV all sessions export works ({len(lines)} lines)")
        print(f"   Headers: {lines[0][:100]}...")
        return True
    else:
        print(f"❌ CSV all sessions export failed: {response.status_code}")
        return False

def main():
    print("=" * 60)
    print("Testing Export Functionality")
    print("=" * 60)
    print()
    
    # Login
    cookies = login()
    if not cookies:
        return
    
    print()
    
    # Create session
    session_id = test_session_creation(cookies)
    if not session_id:
        return
    
    print()
    
    # Complete full session workflow
    print("Testing complete session workflow...")
    test_pre_survey(session_id, cookies)
    test_chat(session_id, cookies)
    test_post_survey(session_id, cookies)
    
    print()
    print("=" * 60)
    print("Testing Export Endpoints")
    print("=" * 60)
    print()
    
    # Test exports
    test_html_export(session_id, cookies)
    test_csv_session_export(session_id, cookies)
    test_csv_all_sessions_export(cookies)
    
    print()
    print("=" * 60)
    print("✅ All tests completed!")
    print("=" * 60)
    print()
    print("Export endpoints available:")
    print(f"  - HTML: GET /session/<id>/export")
    print(f"  - CSV Session: GET /export/csv/session/<id>")
    print(f"  - CSV All: GET /export/csv/all-sessions")

if __name__ == "__main__":
    main()
