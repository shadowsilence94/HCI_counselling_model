#!/usr/bin/env python3
"""
Render Deployment Simulation Test
Tests all functionality as it would work on Render
"""
import sys
import requests
import time
from datetime import datetime

def test_render_deployment(base_url="http://127.0.0.1:5001"):
    """
    Comprehensive test simulating Render deployment
    """
    print("=" * 70)
    print("RENDER DEPLOYMENT SIMULATION TEST")
    print("=" * 70)
    print(f"\nTesting against: {base_url}")
    print(f"Test started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
    
    results = {
        'passed': [],
        'failed': []
    }
    
    # Test 1: Health Check
    print("1️⃣  Testing Health Check (GET /)")
    try:
        r = requests.get(base_url, timeout=10)
        if r.status_code == 200:
            results['passed'].append("Health Check")
            print("   ✅ Server is responding")
        else:
            results['failed'].append("Health Check")
            print(f"   ❌ Server returned {r.status_code}")
    except Exception as e:
        results['failed'].append("Health Check")
        print(f"   ❌ Connection failed: {e}")
        print("\n❌ CRITICAL: Cannot connect to server. Stopping tests.")
        return results
    
    # Test 2: Login
    print("\n2️⃣  Testing Authentication (POST /login)")
    try:
        r = requests.post(
            f"{base_url}/login",
            json={"username": "hcionlyhuman", "password": "hsab2025"},
            timeout=10
        )
        if r.status_code == 200 and r.json().get('success'):
            cookies = r.cookies
            results['passed'].append("Authentication")
            print("   ✅ Login successful")
        else:
            results['failed'].append("Authentication")
            print(f"   ❌ Login failed: {r.text}")
            return results
    except Exception as e:
        results['failed'].append("Authentication")
        print(f"   ❌ Error: {e}")
        return results
    
    # Test 3: Session Creation
    print("\n3️⃣  Testing Session Creation (POST /session/create)")
    try:
        r = requests.post(
            f"{base_url}/session/create",
            json={"name": "Render Test Session"},
            cookies=cookies,
            timeout=10
        )
        if r.status_code == 200:
            session_id = r.json()['session_id']
            results['passed'].append("Session Creation")
            print(f"   ✅ Session created (ID: {session_id})")
        else:
            results['failed'].append("Session Creation")
            print(f"   ❌ Failed: {r.text}")
            return results
    except Exception as e:
        results['failed'].append("Session Creation")
        print(f"   ❌ Error: {e}")
        return results
    
    # Test 4: Pre-Survey
    print("\n4️⃣  Testing Pre-Survey (POST /session/<id>/pre-survey)")
    try:
        r = requests.post(
            f"{base_url}/session/{session_id}/pre-survey",
            json={
                "mood": "3",
                "anxiety_level": "7",
                "stress_level": "8",
                "motivation": "5",
                "concerns": "Testing deployment stress levels"
            },
            cookies=cookies,
            timeout=10
        )
        if r.status_code == 200:
            results['passed'].append("Pre-Survey")
            print("   ✅ Pre-survey submitted")
        else:
            results['failed'].append("Pre-Survey")
            print(f"   ❌ Failed: {r.text}")
    except Exception as e:
        results['failed'].append("Pre-Survey")
        print(f"   ❌ Error: {e}")
    
    # Test 5: Chat/Gemini API
    print("\n5️⃣  Testing Chat with Gemini API (POST /chat/<id>)")
    try:
        r = requests.post(
            f"{base_url}/chat/{session_id}",
            json={"message": "I'm worried about my project deployment."},
            cookies=cookies,
            timeout=30  # Longer timeout for API call
        )
        if r.status_code == 200 and 'response' in r.json():
            results['passed'].append("Chat/Gemini API")
            response = r.json()['response']
            print(f"   ✅ AI Response received ({len(response)} chars)")
            print(f"   Response preview: {response[:60]}...")
        else:
            results['failed'].append("Chat/Gemini API")
            print(f"   ❌ Failed: {r.text}")
    except Exception as e:
        results['failed'].append("Chat/Gemini API")
        print(f"   ❌ Error: {e}")
    
    # Test 6: Message Rating
    print("\n6️⃣  Testing Message Rating (POST /message/<id>/<msg_id>/rate)")
    try:
        r = requests.post(
            f"{base_url}/message/{session_id}/1/rate",
            json={"rating": 5},
            cookies=cookies,
            timeout=10
        )
        if r.status_code == 200:
            results['passed'].append("Message Rating")
            print("   ✅ Message rated successfully")
        else:
            results['failed'].append("Message Rating")
            print(f"   ❌ Failed: {r.text}")
    except Exception as e:
        results['failed'].append("Message Rating")
        print(f"   ❌ Error: {e}")
    
    # Test 7: Post-Survey
    print("\n7️⃣  Testing Post-Survey (POST /session/<id>/post-survey)")
    try:
        r = requests.post(
            f"{base_url}/session/{session_id}/post-survey",
            json={
                "mood_after": "4",
                "anxiety_level_after": "5",
                "stress_level_after": "6",
                "helpfulness": "9",
                "satisfaction": "9",
                "would_recommend": "yes",
                "feedback": "Deployment test completed successfully!"
            },
            cookies=cookies,
            timeout=10
        )
        if r.status_code == 200:
            results['passed'].append("Post-Survey")
            print("   ✅ Post-survey submitted")
        else:
            results['failed'].append("Post-Survey")
            print(f"   ❌ Failed: {r.text}")
    except Exception as e:
        results['failed'].append("Post-Survey")
        print(f"   ❌ Error: {e}")
    
    # Test 8: HTML Export
    print("\n8️⃣  Testing HTML Export (GET /session/<id>/export)")
    try:
        r = requests.get(
            f"{base_url}/session/{session_id}/export",
            cookies=cookies,
            timeout=10
        )
        if r.status_code == 200 and 'text/html' in r.headers.get('Content-Type', ''):
            results['passed'].append("HTML Export")
            print(f"   ✅ HTML export working ({len(r.content)} bytes)")
        else:
            results['failed'].append("HTML Export")
            print(f"   ❌ Failed: {r.status_code}")
    except Exception as e:
        results['failed'].append("HTML Export")
        print(f"   ❌ Error: {e}")
    
    # Test 9: CSV Session Export
    print("\n9️⃣  Testing CSV Session Export (GET /export/csv/session/<id>)")
    try:
        r = requests.get(
            f"{base_url}/export/csv/session/{session_id}",
            cookies=cookies,
            timeout=10
        )
        if r.status_code == 200 and 'text/csv' in r.headers.get('Content-Type', ''):
            lines = r.text.split('\n')
            results['passed'].append("CSV Session Export")
            print(f"   ✅ CSV export working ({len(lines)} lines)")
            # Verify empathy markers column exists
            if 'Empathy_Markers' in r.text or 'Reflective_Statements' in r.text:
                print(f"   ✅ Empathy markers analysis included")
        else:
            results['failed'].append("CSV Session Export")
            print(f"   ❌ Failed: {r.status_code}")
    except Exception as e:
        results['failed'].append("CSV Session Export")
        print(f"   ❌ Error: {e}")
    
    # Test 10: CSV All Sessions Export
    print("\n🔟 Testing CSV All Sessions Export (GET /export/csv/all-sessions)")
    try:
        r = requests.get(
            f"{base_url}/export/csv/all-sessions",
            cookies=cookies,
            timeout=10
        )
        if r.status_code == 200 and 'text/csv' in r.headers.get('Content-Type', ''):
            lines = r.text.split('\n')
            results['passed'].append("CSV All Sessions Export")
            print(f"   ✅ CSV all sessions export working ({len(lines)} lines)")
            # Verify research data columns
            if 'Mood_Change' in r.text and 'Anxiety_Reduction' in r.text:
                print(f"   ✅ Change scores calculation included")
        else:
            results['failed'].append("CSV All Sessions Export")
            print(f"   ❌ Failed: {r.status_code}")
    except Exception as e:
        results['failed'].append("CSV All Sessions Export")
        print(f"   ❌ Error: {e}")
    
    # Test 11: Session Retrieval
    print("\n1️⃣1️⃣  Testing Session Retrieval (GET /session/<id>)")
    try:
        r = requests.get(
            f"{base_url}/session/{session_id}",
            cookies=cookies,
            timeout=10
        )
        if r.status_code == 200:
            session_data = r.json()['session']
            results['passed'].append("Session Retrieval")
            print(f"   ✅ Session data retrieved")
            print(f"   Duration: {session_data.get('session_duration', 0)} seconds")
            print(f"   Messages: {len(session_data.get('messages', []))}")
        else:
            results['failed'].append("Session Retrieval")
            print(f"   ❌ Failed: {r.status_code}")
    except Exception as e:
        results['failed'].append("Session Retrieval")
        print(f"   ❌ Error: {e}")
    
    # Test 12: Logout
    print("\n1️⃣2️⃣  Testing Logout (POST /logout)")
    try:
        r = requests.post(
            f"{base_url}/logout",
            cookies=cookies,
            timeout=10
        )
        if r.status_code == 200:
            results['passed'].append("Logout")
            print("   ✅ Logout successful")
        else:
            results['failed'].append("Logout")
            print(f"   ❌ Failed: {r.text}")
    except Exception as e:
        results['failed'].append("Logout")
        print(f"   ❌ Error: {e}")
    
    return results

def print_summary(results):
    """Print test summary"""
    print("\n" + "=" * 70)
    print("TEST SUMMARY")
    print("=" * 70)
    
    total_tests = len(results['passed']) + len(results['failed'])
    passed = len(results['passed'])
    failed = len(results['failed'])
    
    print(f"\nTotal Tests: {total_tests}")
    print(f"✅ Passed: {passed}")
    print(f"❌ Failed: {failed}")
    print(f"Success Rate: {(passed/total_tests*100):.1f}%")
    
    if results['passed']:
        print("\n✅ Passed Tests:")
        for test in results['passed']:
            print(f"   • {test}")
    
    if results['failed']:
        print("\n❌ Failed Tests:")
        for test in results['failed']:
            print(f"   • {test}")
    
    print("\n" + "=" * 70)
    
    if failed == 0:
        print("🎉 ALL TESTS PASSED! Ready for Render deployment.")
        print("=" * 70)
        return 0
    else:
        print("⚠️  Some tests failed. Please fix before deploying.")
        print("=" * 70)
        return 1

if __name__ == "__main__":
    # Allow custom base URL for testing deployed app
    base_url = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:5001"
    
    results = test_render_deployment(base_url)
    exit_code = print_summary(results)
    
    print("\n💡 Next Steps:")
    print("   1. If all tests pass locally, push to GitHub")
    print("   2. Deploy to Render following RENDER_DEPLOYMENT_TEST.md")
    print("   3. Run this script against your Render URL:")
    print(f"      python test_render_deployment.py https://your-app.onrender.com")
    print()
    
    sys.exit(exit_code)
