"""
Redis Caching Configuration
Enterprise-grade caching for performance
"""

import os
import json
import redis
from typing import Optional, Any
from functools import wraps
import hashlib

# Redis configuration
REDIS_HOST = os.getenv("REDIS_HOST", "localhost")
REDIS_PORT = int(os.getenv("REDIS_PORT", 6379))
REDIS_DB = int(os.getenv("REDIS_DB", 0))
REDIS_PASSWORD = os.getenv("REDIS_PASSWORD", None)

# Redis connection pool
redis_pool = None
redis_client = None

def init_redis():
    """Initialize Redis connection"""
    global redis_pool, redis_client
    try:
        redis_pool = redis.ConnectionPool(
            host=REDIS_HOST,
            port=REDIS_PORT,
            db=REDIS_DB,
            password=REDIS_PASSWORD,
            decode_responses=True,
            max_connections=50
        )
        redis_client = redis.Redis(connection_pool=redis_pool)
        # Test connection
        redis_client.ping()
        print("✅ Redis connected successfully")
        return True
    except Exception as e:
        print(f"⚠️ Redis not available: {e}")
        redis_client = None
        return False

# Initialize on import
REDIS_AVAILABLE = init_redis()

class CacheManager:
    """Enterprise caching manager"""
    
    def __init__(self):
        self.client = redis_client
        self.default_ttl = 3600  # 1 hour default
    
    def get(self, key: str) -> Optional[Any]:
        """Get value from cache"""
        if not self.client:
            return None
        try:
            value = self.client.get(key)
            if value:
                return json.loads(value)
            return None
        except Exception as e:
            print(f"Cache get error: {e}")
            return None
    
    def set(self, key: str, value: Any, ttl: Optional[int] = None) -> bool:
        """Set value in cache"""
        if not self.client:
            return False
        try:
            ttl = ttl or self.default_ttl
            serialized = json.dumps(value)
            return self.client.setex(key, ttl, serialized)
        except Exception as e:
            print(f"Cache set error: {e}")
            return False
    
    def delete(self, key: str) -> bool:
        """Delete key from cache"""
        if not self.client:
            return False
        try:
            return bool(self.client.delete(key))
        except Exception as e:
            print(f"Cache delete error: {e}")
            return False
    
    def exists(self, key: str) -> bool:
        """Check if key exists"""
        if not self.client:
            return False
        try:
            return bool(self.client.exists(key))
        except Exception:
            return False
    
    def clear_pattern(self, pattern: str) -> int:
        """Clear all keys matching pattern"""
        if not self.client:
            return 0
        try:
            keys = self.client.keys(pattern)
            if keys:
                return self.client.delete(*keys)
            return 0
        except Exception as e:
            print(f"Cache clear error: {e}")
            return 0
    
    def increment(self, key: str, amount: int = 1) -> Optional[int]:
        """Increment counter"""
        if not self.client:
            return None
        try:
            return self.client.incrby(key, amount)
        except Exception:
            return None

# Global cache manager
cache_manager = CacheManager()

def cache_key(*args, **kwargs) -> str:
    """Generate cache key from arguments"""
    key_str = json.dumps({"args": args, "kwargs": kwargs}, sort_keys=True)
    return hashlib.md5(key_str.encode()).hexdigest()

def cached(ttl: int = 3600, key_prefix: str = ""):
    """Decorator for caching function results"""
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            # Generate cache key
            cache_key_str = f"{key_prefix}:{func.__name__}:{cache_key(*args, **kwargs)}"
            
            # Try to get from cache
            cached_result = cache_manager.get(cache_key_str)
            if cached_result is not None:
                return cached_result
            
            # Execute function
            result = func(*args, **kwargs)
            
            # Store in cache
            cache_manager.set(cache_key_str, result, ttl)
            
            return result
        return wrapper
    return decorator

# Cache keys
CACHE_KEYS = {
    "STATS": "stats:global",
    "PROFILE": "profile:{id}",
    "COMPANY": "company:{id}",
    "SEARCH": "search:{query_hash}",
    "COUNTRY_STATS": "stats:country:{country}",
    "INDUSTRY_STATS": "stats:industry:{industry}",
}



