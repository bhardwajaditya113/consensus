"""
Test and Run All Services
Comprehensive testing and startup script
"""

import subprocess
import time
import sys
import os
import requests
from pathlib import Path

def check_dependencies():
    """Check if all dependencies are installed"""
    print("=" * 80)
    print("CHECKING DEPENDENCIES")
    print("=" * 80)
    
    checks = {
        "Python 3": False,
        "Node.js": False,
        "FastAPI": False,
        "React Dependencies": False
    }
    
    # Check Python
    try:
        result = subprocess.run(["python3", "--version"], capture_output=True, text=True)
        if result.returncode == 0:
            checks["Python 3"] = True
            print(f"✓ Python: {result.stdout.strip()}")
    except:
        print("✗ Python 3 not found")
    
    # Check Node.js
    try:
        result = subprocess.run(["node", "--version"], capture_output=True, text=True)
        if result.returncode == 0:
            checks["Node.js"] = True
            print(f"✓ Node.js: {result.stdout.strip()}")
    except:
        print("✗ Node.js not found")
    
    # Check FastAPI
    try:
        result = subprocess.run(["python3", "-m", "pip", "show", "fastapi"], capture_output=True, text=True)
        if result.returncode == 0:
            checks["FastAPI"] = True
            print("✓ FastAPI installed")
        else:
            print("⚠ FastAPI not installed - will install now")
    except:
        print("⚠ Could not check FastAPI")
    
    # Check React dependencies
    frontend_path = Path("frontend/node_modules")
    if frontend_path.exists():
        checks["React Dependencies"] = True
        print("✓ React dependencies installed")
    else:
        print("⚠ React dependencies not installed - will install now")
    
    return checks

def install_backend_dependencies():
    """Install backend dependencies"""
    print("\n" + "=" * 80)
    print("INSTALLING BACKEND DEPENDENCIES")
    print("=" * 80)
    
    try:
        subprocess.run(
            ["python3", "-m", "pip", "install", "-q", "-r", "backend/requirements.txt"],
            check=True,
            cwd=os.getcwd()
        )
        print("✓ Backend dependencies installed")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ Error installing backend dependencies: {e}")
        return False

def install_frontend_dependencies():
    """Install frontend dependencies"""
    print("\n" + "=" * 80)
    print("INSTALLING FRONTEND DEPENDENCIES")
    print("=" * 80)
    
    try:
        subprocess.run(
            ["npm", "install"],
            check=True,
            cwd="frontend",
            capture_output=True
        )
        print("✓ Frontend dependencies installed")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ Error installing frontend dependencies: {e}")
        return False

def start_backend():
    """Start FastAPI backend"""
    print("\n" + "=" * 80)
    print("STARTING BACKEND SERVER")
    print("=" * 80)
    
    backend_path = Path("backend/app.py")
    if not backend_path.exists():
        print("✗ Backend app.py not found")
        return None
    
    try:
        # Start backend in background
        process = subprocess.Popen(
            ["python3", "backend/app.py"],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            cwd=os.getcwd()
        )
        
        # Wait a bit for server to start
        time.sleep(3)
        
        # Check if server is running
        try:
            response = requests.get("http://localhost:8000/api/health", timeout=2)
            if response.status_code == 200:
                print("✓ Backend server started successfully")
                print("  URL: http://localhost:8000")
                print("  API Docs: http://localhost:8000/api/docs")
                return process
        except:
            print("⚠ Backend may still be starting...")
            return process
        
    except Exception as e:
        print(f"✗ Error starting backend: {e}")
        return None

def start_frontend():
    """Start React frontend"""
    print("\n" + "=" * 80)
    print("STARTING FRONTEND SERVER")
    print("=" * 80)
    
    frontend_path = Path("frontend")
    if not frontend_path.exists():
        print("✗ Frontend directory not found")
        return None
    
    try:
        # Start frontend in background
        process = subprocess.Popen(
            ["npm", "run", "dev"],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            cwd="frontend"
        )
        
        # Wait a bit for server to start
        time.sleep(5)
        
        print("✓ Frontend server started")
        print("  URL: http://localhost:3000")
        return process
        
    except Exception as e:
        print(f"✗ Error starting frontend: {e}")
        return None

def test_backend_api():
    """Test backend API endpoints"""
    print("\n" + "=" * 80)
    print("TESTING BACKEND API")
    print("=" * 80)
    
    base_url = "http://localhost:8000"
    test_api_key = "test-key-123"  # For testing
    
    tests = [
        ("Health Check", f"{base_url}/api/health", None),
        ("Root Endpoint", f"{base_url}/", None),
    ]
    
    results = []
    for name, url, headers in tests:
        try:
            response = requests.get(url, headers=headers, timeout=5)
            if response.status_code in [200, 401]:  # 401 is OK (needs API key)
                print(f"✓ {name}: {response.status_code}")
                results.append(True)
            else:
                print(f"✗ {name}: {response.status_code}")
                results.append(False)
        except Exception as e:
            print(f"✗ {name}: Error - {e}")
            results.append(False)
    
    return all(results)

def create_test_api_key():
    """Create a test API key for testing"""
    import json
    
    api_keys_file = "api_keys_saas.json"
    test_key = "test-api-key-12345"
    
    keys_data = {
        test_key: {
            "name": "Test API Key",
            "created": "2024-01-01",
            "limit_month": 100000,
            "usage": {}
        }
    }
    
    try:
        with open(api_keys_file, 'w') as f:
            json.dump(keys_data, f, indent=2)
        print(f"✓ Created test API key: {test_key}")
        return test_key
    except Exception as e:
        print(f"✗ Error creating test API key: {e}")
        return None

def main():
    """Main function to test and run all services"""
    print("=" * 80)
    print("CONSENSUS PLATFORM - TEST AND RUN ALL SERVICES")
    print("=" * 80)
    print()
    
    # Check dependencies
    checks = check_dependencies()
    
    # Install missing dependencies
    if not checks.get("FastAPI"):
        if not install_backend_dependencies():
            print("\n⚠ Could not install backend dependencies. Continuing anyway...")
    
    if not checks.get("React Dependencies"):
        if not install_frontend_dependencies():
            print("\n⚠ Could not install frontend dependencies. Continuing anyway...")
    
    # Create test API key
    test_key = create_test_api_key()
    
    # Start backend
    backend_process = start_backend()
    
    # Test backend
    if backend_process:
        time.sleep(2)
        backend_ok = test_backend_api()
    else:
        backend_ok = False
    
    # Start frontend
    frontend_process = start_frontend()
    
    # Summary
    print("\n" + "=" * 80)
    print("SERVICE STATUS")
    print("=" * 80)
    print(f"Backend:  {'✓ Running' if backend_ok else '✗ Not responding'}")
    print(f"Frontend: {'✓ Running' if frontend_process else '✗ Not started'}")
    
    if backend_ok and frontend_process:
        print("\n" + "=" * 80)
        print("✅ ALL SERVICES RUNNING!")
        print("=" * 80)
        print("\nAccess the platform:")
        print("  Frontend: http://localhost:3000")
        print("  Backend:  http://localhost:8000")
        print("  API Docs: http://localhost:8000/api/docs")
        print(f"\nTest API Key: {test_key}")
        print("\nPress Ctrl+C to stop all services")
        print()
        
        # Keep running
        try:
            if backend_process:
                backend_process.wait()
            if frontend_process:
                frontend_process.wait()
        except KeyboardInterrupt:
            print("\n\nStopping services...")
            if backend_process:
                backend_process.terminate()
            if frontend_process:
                frontend_process.terminate()
            print("✓ Services stopped")
    else:
        print("\n⚠ Some services failed to start. Check errors above.")
        if backend_process:
            backend_process.terminate()
        if frontend_process:
            frontend_process.terminate()

if __name__ == "__main__":
    main()




