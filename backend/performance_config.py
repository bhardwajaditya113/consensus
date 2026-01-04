"""
Performance Optimization Configuration
Enterprise-grade performance tuning
"""

import os
from fastapi import Request
from fastapi.middleware.gzip import GZipMiddleware
from fastapi.responses import Response
import time
import gzip

# Performance settings
ENABLE_GZIP = os.getenv("ENABLE_GZIP", "true").lower() == "true"
ENABLE_CACHE_HEADERS = os.getenv("ENABLE_CACHE_HEADERS", "true").lower() == "true"
CACHE_MAX_AGE = int(os.getenv("CACHE_MAX_AGE", 3600))  # 1 hour

class PerformanceMiddleware:
    """Performance optimization middleware"""
    
    def __init__(self, app):
        self.app = app
    
    async def __call__(self, scope, receive, send):
        if scope["type"] == "http":
            # Add performance headers
            async def send_wrapper(message):
                if message["type"] == "http.response.start":
                    headers = dict(message.get("headers", []))
                    
                    # Cache headers
                    if ENABLE_CACHE_HEADERS:
                        headers[b"cache-control"] = f"public, max-age={CACHE_MAX_AGE}".encode()
                        headers[b"etag"] = str(int(time.time())).encode()
                    
                    # Performance headers
                    headers[b"x-content-type-options"] = b"nosniff"
                    headers[b"x-frame-options"] = b"DENY"
                    headers[b"x-xss-protection"] = b"1; mode=block"
                    
                    message["headers"] = list(headers.items())
                
                await send(message)
            
            await self.app(scope, receive, send_wrapper)
        else:
            await self.app(scope, receive, send)

# Query optimization
QUERY_OPTIMIZATION = {
    "default_limit": 100,
    "max_limit": 1000,
    "default_offset": 0,
    "enable_pagination": True,
    "enable_count_cache": True,
}

# Database query hints
DB_QUERY_HINTS = {
    "use_indexes": True,
    "enable_explain": False,  # Set to True for query analysis
    "connection_timeout": 30,
    "query_timeout": 60,
}

# API rate limiting (advanced)
RATE_LIMIT_CONFIG = {
    "enabled": True,
    "default_limit": 100,  # requests per minute
    "burst_limit": 200,  # burst requests
    "window_size": 60,  # seconds
}

# Response compression
COMPRESSION_CONFIG = {
    "enabled": ENABLE_GZIP,
    "min_size": 1000,  # bytes
    "compression_level": 6,
}

def optimize_query(query: str, limit: int = None, offset: int = None) -> str:
    """Optimize SQL query"""
    # Add LIMIT if not present
    if limit and "LIMIT" not in query.upper():
        query += f" LIMIT {limit}"
    
    # Add OFFSET if not present
    if offset and "OFFSET" not in query.upper():
        query += f" OFFSET {offset}"
    
    return query

# Connection pooling config
POOL_CONFIG = {
    "pool_size": 20,
    "max_overflow": 40,
    "pool_timeout": 30,
    "pool_recycle": 3600,
    "pool_pre_ping": True,
}



