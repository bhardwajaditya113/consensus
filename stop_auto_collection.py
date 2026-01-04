"""
Stop Automatic Profile Collection
"""

import os
import signal

def stop_auto_collection():
    """Stop automatic collection"""
    pid_file = os.path.join(os.path.dirname(__file__), "auto_collector.pid")
    
    if not os.path.exists(pid_file):
        print("⚠️  Auto collector PID file not found")
        return
    
    with open(pid_file, 'r') as f:
        pid = int(f.read().strip())
    
    try:
        os.kill(pid, signal.SIGTERM)
        print(f"✅ Stopped auto collector (PID: {pid})")
        os.remove(pid_file)
    except ProcessLookupError:
        print(f"⚠️  Process {pid} not found (may have already stopped)")
        os.remove(pid_file)
    except Exception as e:
        print(f"❌ Error stopping collector: {e}")


if __name__ == "__main__":
    stop_auto_collection()




