"""
Start Automatic Profile Collection
Runs in background to continuously collect profiles
"""

import subprocess
import sys
import os
import time

def start_auto_collection():
    """Start automatic collection in background"""
    script_path = os.path.join(os.path.dirname(__file__), "auto_collector.py")
    
    print("=" * 80)
    print("🚀 STARTING AUTO COLLECTION")
    print("=" * 80)
    print()
    print("Starting background collector...")
    print("This will continuously collect profiles from public APIs")
    print("Target: 10,000,000,000 profiles (1000 crores)")
    print()
    
    # Start in background
    process = subprocess.Popen(
        [sys.executable, script_path],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        cwd=os.path.dirname(__file__)
    )
    
    # Save PID
    pid_file = os.path.join(os.path.dirname(__file__), "auto_collector.pid")
    with open(pid_file, 'w') as f:
        f.write(str(process.pid))
    
    print(f"✅ Auto collector started (PID: {process.pid})")
    print(f"   PID saved to: {pid_file}")
    print()
    print("📊 Collection Status:")
    print("   • Running in background")
    print("   • Profiles will be saved automatically")
    print("   • UI will show updated counts")
    print()
    print("🛑 To stop:")
    print(f"   kill {process.pid}")
    print(f"   or: python3 stop_auto_collection.py")
    print()
    print("=" * 80)
    
    return process.pid


if __name__ == "__main__":
    pid = start_auto_collection()
    print(f"✅ Collection started! PID: {pid}")




