"""
API Key Manager - Manages multiple API keys for rate limit bypass
"""

import json
import time
from typing import List, Dict, Optional
from collections import defaultdict
from datetime import datetime, timedelta
import random

class APIKeyManager:
    """Manages multiple API keys with rotation and load balancing"""
    
    def __init__(self, config_file: str = "api_keys.json"):
        self.config_file = config_file
        self.keys = {}
        self.usage = defaultdict(lambda: {
            'requests': 0,
            'last_used': None,
        })
        self.rate_limits = {}
        self.blocked_keys = set()
        self.load_config()
    
    def load_config(self):
        """Load API keys from config file"""
        try:
            with open(self.config_file, 'r') as f:
                config = json.load(f)
                self.keys = config.get('keys', {})
                self.rate_limits = config.get('rate_limits', {})
        except FileNotFoundError:
            print(f"Config file not found: {self.config_file}")
            print("Creating template...")
            self.create_template()
    
    def create_template(self):
        """Create template config file"""
        template = {
            "keys": {
                "linkedin": [],
                "crunchbase": [],
                "twitter": [],
                "github": [],
                "hunter_io": [],
                "clearbit": [],
                "google_places": [],
                "opencorporates": []
            },
            "rate_limits": {
                "linkedin": 100,
                "crunchbase": 50,
                "twitter": 300,
                "github": 5000,
                "hunter_io": 100,
                "clearbit": 200,
                "google_places": 50,
                "opencorporates": 100
            }
        }
        with open(self.config_file, 'w') as f:
            json.dump(template, f, indent=2)
        print(f"Template created: {self.config_file}")
        print("Please add your API keys to this file.")
    
    def add_key(self, service: str, key: str, key_name: str = None):
        """Add an API key for a service"""
        if service not in self.keys:
            self.keys[service] = []
        
        key_data = {
            'key': key,
            'name': key_name or f"key_{len(self.keys[service]) + 1}",
            'added': datetime.now().isoformat()
        }
        self.keys[service].append(key_data)
        self.save_config()
    
    def get_key(self, service: str) -> Optional[str]:
        """Get the best available API key for a service"""
        if service not in self.keys or not self.keys[service]:
            return None
        
        # Filter out blocked keys
        available_keys = [
            k for k in self.keys[service]
            if k['key'] not in self.blocked_keys
        ]
        
        if not available_keys:
            # Reset blocked keys if all are blocked
            self.blocked_keys.clear()
            available_keys = self.keys[service]
        
        # Get key with least recent usage
        if available_keys:
            key_data = min(available_keys, key=lambda k: self.usage[k['key']]['last_used'] or datetime.min)
            key = key_data['key']
            
            # Update usage
            self.usage[key]['requests'] += 1
            self.usage[key]['last_used'] = datetime.now()
            
            return key
        
        return None
    
    def block_key(self, service: str, key: str, reason: str = "Rate limited"):
        """Block an API key (e.g., due to rate limiting)"""
        self.blocked_keys.add(key)
        print(f"⚠️  Blocked {service} key: {reason}")
    
    def unblock_key(self, key: str):
        """Unblock an API key"""
        self.blocked_keys.discard(key)
    
    def get_usage_stats(self, service: str = None) -> Dict:
        """Get usage statistics"""
        if service:
            return {
                'service': service,
                'total_keys': len(self.keys.get(service, [])),
                'available_keys': len([k for k in self.keys.get(service, []) if k['key'] not in self.blocked_keys]),
                'blocked_keys': len([k for k in self.keys.get(service, []) if k['key'] in self.blocked_keys]),
                'total_requests': sum(self.usage[k['key']]['requests'] for k in self.keys.get(service, []))
            }
        else:
            return {
                'services': list(self.keys.keys()),
                'total_keys': sum(len(keys) for keys in self.keys.values()),
                'total_requests': sum(usage['requests'] for usage in self.usage.values())
            }
    
    def save_config(self):
        """Save configuration to file"""
        config = {
            'keys': self.keys,
            'rate_limits': self.rate_limits
        }
        with open(self.config_file, 'w') as f:
            json.dump(config, f, indent=2)
    
    def get_rate_limit(self, service: str) -> int:
        """Get rate limit for a service"""
        return self.rate_limits.get(service, 100)
    
    def calculate_capacity(self, service: str) -> int:
        """Calculate total API capacity for a service"""
        available_keys = len([k for k in self.keys.get(service, []) if k['key'] not in self.blocked_keys])
        rate_limit = self.get_rate_limit(service)
        return available_keys * rate_limit

# Example usage
if __name__ == "__main__":
    print("=" * 80)
    print("API KEY MANAGER")
    print("=" * 80)
    
    manager = APIKeyManager("api_keys.json")
    
    # Add example keys (replace with real keys)
    print("\nAdding example keys...")
    manager.add_key("linkedin", "example_linkedin_key_1", "LinkedIn Key 1")
    manager.add_key("linkedin", "example_linkedin_key_2", "LinkedIn Key 2")
    manager.add_key("crunchbase", "example_crunchbase_key_1", "Crunchbase Key 1")
    
    # Get keys
    print("\nGetting keys...")
    linkedin_key = manager.get_key("linkedin")
    print(f"LinkedIn Key: {linkedin_key[:20]}..." if linkedin_key else "No LinkedIn key available")
    
    crunchbase_key = manager.get_key("crunchbase")
    print(f"Crunchbase Key: {crunchbase_key[:20]}..." if crunchbase_key else "No Crunchbase key available")
    
    # Usage stats
    print("\nUsage Statistics:")
    stats = manager.get_usage_stats()
    print(f"  Total Services: {len(stats['services'])}")
    print(f"  Total Keys: {stats['total_keys']}")
    
    # Capacity calculation
    print("\nAPI Capacity:")
    for service in manager.keys.keys():
        capacity = manager.calculate_capacity(service)
        print(f"  {service}: {capacity} req/sec ({len(manager.keys[service])} keys × {manager.get_rate_limit(service)} req/sec)")
    
    print("\n✓ API Key Manager ready!")
    print("\nNext steps:")
    print("  1. Add real API keys to api_keys.json")
    print("  2. Use manager.get_key(service) in collection scripts")
    print("  3. Monitor usage with get_usage_stats()")




