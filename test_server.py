import subprocess
import sys

# Start server in background
proc = subprocess.Popen(
    [sys.executable, "main.py"],
    cwd=r"C:\Users\uchenik\Desktop\not_barer",
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE
)

print(f"Server started with PID: {proc.pid}")
print("Waiting for server to start...")
import time
time.sleep(3)

# Test if server is running
import requests
try:
    r = requests.get("http://localhost:5000/api/places", timeout=5)
    print("\nOK Server is running!")
    print(f"Status: {r.status_code}")
    print(f"Content-Type: {r.headers.get('Content-Type')}")
    print(f"Response: {r.text[:300]}")
except requests.exceptions.ConnectionError:
    print("\nFAIL Server failed to start")
    stdout, stderr = proc.communicate()
    print(f"STDOUT: {stdout.decode()}")
    print(f"STDERR: {stderr.decode()}")
except Exception as e:
    print(f"\nFAIL Error: {e}")
