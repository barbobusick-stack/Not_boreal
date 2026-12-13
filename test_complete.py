import subprocess
import sys
import time
import requests
import os

PROJECT_DIR = r"C:\Users\uchenik\Desktop\not_barer"

print("=" * 80)
print("STARTING SERVER AND RUNNING TESTS")
print("=" * 80)

# Start server
print("\n[1/4] Starting Flask server...")
proc = subprocess.Popen(
    [sys.executable, "main.py"],
    cwd=PROJECT_DIR,
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE
)

# Wait for server to start
print("[2/4] Waiting for server to start...")
time.sleep(3)

BASE_URL = "http://localhost:5000"
all_passed = True
results = []

try:
    # Test API endpoints
    print("\n[3/4] Testing API endpoints...")
    api_tests = [
        ("GET /api/places", f"{BASE_URL}/api/places"),
        ("GET /api/places/1", f"{BASE_URL}/api/places/1"),
        ("GET /api/reports", f"{BASE_URL}/api/reports"),
    ]
    
    for name, url in api_tests:
        try:
            r = requests.get(url, timeout=5)
            content_type = r.headers.get("Content-Type", "")
            is_json = "application/json" in content_type
            passed = r.status_code == 200 and is_json
            
            if not passed:
                all_passed = False
            
            icon = "OK" if passed else "FAIL"
            print(f"  [{icon}] {name} - Status: {r.status_code}, Content-Type: {content_type}")
            results.append((name, passed))
        except Exception as e:
            all_passed = False
            print(f"  [FAIL] {name} - Error: {e}")
            results.append((name, False))
    
    # Test page endpoints
    print("\n[4/4] Testing page endpoints...")
    page_tests = [
        ("GET /", f"{BASE_URL}/"),
        ("GET /map", f"{BASE_URL}/map"),
        ("GET /objects", f"{BASE_URL}/objects"),
        ("GET /objects/1", f"{BASE_URL}/objects/1"),
    ]
    
    for name, url in page_tests:
        try:
            r = requests.get(url, timeout=5)
            content_type = r.headers.get("Content-Type", "")
            is_html = "text/html" in content_type
            passed = r.status_code == 200 and is_html
            
            if not passed:
                all_passed = False
            
            icon = "OK" if passed else "FAIL"
            print(f"  [{icon}] {name} - Status: {r.status_code}, Content-Type: {content_type}")
            results.append((name, passed))
        except Exception as e:
            all_passed = False
            print(f"  [FAIL] {name} - Error: {e}")
            results.append((name, False))

finally:
    # Stop server
    print("\n" + "=" * 80)
    print("STOPPING SERVER")
    print("=" * 80)
    proc.terminate()
    proc.wait()

# Print summary
print("\n" + "=" * 80)
print("TEST SUMMARY")
print("=" * 80)
for name, passed in results:
    icon = "OK" if passed else "FAIL"
    print(f"  [{icon}] {name}")

print("\n" + "=" * 80)
if all_passed:
    print("ALL TESTS PASSED!")
else:
    print("SOME TESTS FAILED!")
print("=" * 80)

sys.exit(0 if all_passed else 1)
