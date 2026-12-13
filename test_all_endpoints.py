import requests
import sys

BASE_URL = "http://localhost:5000"

# API endpoints должны возвращать JSON
api_tests = [
    ("GET /api/places", f"{BASE_URL}/api/places", "GET", True),
    ("GET /api/places/1", f"{BASE_URL}/api/places/1", "GET", True),
    ("GET /api/reports", f"{BASE_URL}/api/reports", "GET", True),
]

# Page endpoints должны возвращать HTML (200 OK)
page_tests = [
    ("GET /", f"{BASE_URL}/", "GET", False),
    ("GET /map", f"{BASE_URL}/map", "GET", False),
    ("GET /objects", f"{BASE_URL}/objects", "GET", False),
    ("GET /objects/1", f"{BASE_URL}/objects/1", "GET", False),
]

print("=" * 80)
print("TESTING ALL ENDPOINTS")
print("=" * 80)

all_passed = True

print("\n--- API ENDPOINTS (должны возвращать JSON) ---")
for name, url, method, expect_json in api_tests:
    try:
        if method == "GET":
            r = requests.get(url, timeout=5)
        
        content_type = r.headers.get("Content-Type", "")
        is_json = "application/json" in content_type
        
        status_icon = "OK" if r.status_code == 200 and is_json else "FAIL"
        
        if r.status_code != 200 or not is_json:
            all_passed = False
        
        print(f"\n[{status_icon}] {name}")
        print(f"    Status: {r.status_code}")
        print(f"    Content-Type: {content_type}")
        if r.status_code != 200:
            print(f"    Response: {r.text[:200]}")
        
    except Exception as e:
        all_passed = False
        print(f"\n[FAIL] {name}")
        print(f"    Error: {e}")

print("\n--- PAGE ENDPOINTS (должны возвращать HTML) ---")
for name, url, method, expect_json in page_tests:
    try:
        if method == "GET":
            r = requests.get(url, timeout=5)
        
        content_type = r.headers.get("Content-Type", "")
        is_html = "text/html" in content_type
        
        status_icon = "OK" if r.status_code == 200 and is_html else "FAIL"
        
        if r.status_code != 200 or not is_html:
            all_passed = False
        
        print(f"\n[{status_icon}] {name}")
        print(f"    Status: {r.status_code}")
        print(f"    Content-Type: {content_type}")
        if r.status_code != 200:
            print(f"    Response: {r.text[:200]}")
        
    except Exception as e:
        all_passed = False
        print(f"\n[FAIL] {name}")
        print(f"    Error: {e}")

print("\n" + "=" * 80)
if all_passed:
    print("ALL TESTS PASSED!")
else:
    print("SOME TESTS FAILED!")
print("=" * 80)

sys.exit(0 if all_passed else 1)
