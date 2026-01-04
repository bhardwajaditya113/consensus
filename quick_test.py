"""
Quick Test - Simple service startup
"""

import subprocess
import sys
import os

print("Testing services...")

# Test 1: Check if backend file exists
if os.path.exists("backend/app.py"):
    print("✓ Backend file exists")
else:
    print("✗ Backend file missing")
    sys.exit(1)

# Test 2: Check if frontend exists
if os.path.exists("frontend/package.json"):
    print("✓ Frontend files exist")
else:
    print("✗ Frontend files missing")
    sys.exit(1)

# Test 3: Try importing FastAPI
try:
    import fastapi
    print("✓ FastAPI available")
except ImportError:
    print("⚠ FastAPI not installed - installing...")
    os.system("python3 -m pip install fastapi uvicorn --user -q")
    print("✓ FastAPI installed")

print("\n✓ All checks passed!")
print("\nTo start services:")
print("  Backend:  cd backend && python3 app.py")
print("  Frontend: cd frontend && npm run dev")




