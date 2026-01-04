"""
Enhanced FastAPI Backend - Enterprise-Grade
World-Class Performance & Scalability
"""

from fastapi import FastAPI, HTTPException, Depends, Security, Request
from fastapi.security import APIKeyHeader
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.gzip import GZipMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from typing import List, Optional, Dict, Any
from datetime import datetime
import os
import sys

# Add current directory to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Import enhanced modules
try:
    from database_config import get_db, get_read_db, create_indexes, USE_POSTGRESQL
    from cache_config import cache_manager, cached, CACHE_KEYS
    from performance_config import PerformanceMiddleware, optimize_query
except ImportError as e:
    print(f"⚠️ Enhanced modules not available: {e}")
    # Fallback to basic
    USE_POSTGRESQL = False
    cache_manager = None

# Initialize FastAPI app
app = FastAPI(
    title="Consensus API - Enterprise Intelligence Platform",
    description="World-Class SaaS API for 10 billion profiles and 359 million companies",
    version="2.0.0",
    docs_url="/api/docs",
    redoc_url="/api/redoc"
)

# Performance middleware
app.add_middleware(GZipMiddleware, minimum_size=1000)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=os.getenv("CORS_ORIGINS", "*").split(","),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# API Key Security
API_KEY_HEADER = APIKeyHeader(name="X-API-Key", auto_error=False)

# Import existing modules
from app import (
    APIKeyManager, verify_api_key, PEOPLE_DB, COMPANIES_DB,
    ProfileResponse, CompanyResponse, StatisticsResponse,
    SearchRequest, APIUsageResponse
)

api_key_manager = APIKeyManager()

# Initialize database indexes on startup
@app.on_event("startup")
async def startup_event():
    """Initialize on startup"""
    print("🚀 Starting Enterprise Consensus Platform...")
    
    if USE_POSTGRESQL:
        print("✅ Using PostgreSQL (Enterprise-grade)")
        create_indexes()
    else:
        print("⚠️ Using SQLite (Development mode)")
    
    if cache_manager and cache_manager.client:
        print("✅ Redis caching enabled")
    else:
        print("⚠️ Redis caching not available")
    
    print("✅ Platform ready!")

# Enhanced health check with performance metrics
@app.get("/api/health")
async def health_check(api_key: Optional[str] = Security(API_KEY_HEADER)):
    """Enhanced health check with system metrics"""
    authenticated = False
    if api_key:
        if api_key_manager.validate_key(api_key):
            authenticated = True
            api_key_manager.increment_usage(api_key)
    
    # System metrics
    metrics = {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "authenticated": authenticated,
        "database": {
            "type": "PostgreSQL" if USE_POSTGRESQL else "SQLite",
            "available": True
        },
        "cache": {
            "type": "Redis" if (cache_manager and cache_manager.client) else "None",
            "available": bool(cache_manager and cache_manager.client)
        },
        "performance": {
            "gzip_enabled": True,
            "caching_enabled": bool(cache_manager and cache_manager.client)
        }
    }
    
    return metrics

# Enhanced statistics with caching
@app.get("/api/statistics", response_model=StatisticsResponse)
@cached(ttl=300, key_prefix="api")  # Cache for 5 minutes
async def get_statistics(api_key: str = Depends(verify_api_key)):
    """Get global statistics (cached)"""
    # Check cache first
    cache_key = CACHE_KEYS["STATS"]
    cached_stats = cache_manager.get(cache_key) if cache_manager else None
    
    if cached_stats:
        return StatisticsResponse(**cached_stats)
    
    # Fetch from database
    stats = {
        "total_profiles": 0,
        "total_companies": 0,
        "investors": 0,
        "founders": 0,
        "ceos": 0,
        "cfos": 0,
        "with_email": 0,
        "with_linkedin": 0,
        "by_country": {},
        "by_industry": {}
    }
    
    # Use read replica for reads if available
    db_context = get_read_db() if USE_POSTGRESQL else get_db()
    
    with db_context() as conn:
        cursor = conn.cursor()
        
        # Optimized queries with indexes
        stats["total_profiles"] = cursor.execute("SELECT COUNT(*) FROM profiles").fetchone()[0]
        stats["investors"] = cursor.execute("SELECT COUNT(*) FROM profiles WHERE is_investor = 1").fetchone()[0]
        stats["with_email"] = cursor.execute("SELECT COUNT(*) FROM profiles WHERE email IS NOT NULL").fetchone()[0]
        stats["with_linkedin"] = cursor.execute("SELECT COUNT(*) FROM profiles WHERE linkedin_url IS NOT NULL").fetchone()[0]
        
        # By country (optimized)
        for row in cursor.execute("SELECT country, COUNT(*) as count FROM profiles WHERE country IS NOT NULL GROUP BY country"):
            stats["by_country"][row["country"]] = row["count"]
    
    # Cache the result
    if cache_manager:
        cache_manager.set(cache_key, stats, ttl=300)
    
    return StatisticsResponse(**stats)

# Enhanced search with caching and optimization
@app.post("/api/profiles/search", response_model=List[ProfileResponse])
async def search_profiles(
    search: SearchRequest,
    api_key: str = Depends(verify_api_key)
):
    """Enhanced search with caching and query optimization"""
    # Generate cache key
    cache_key_str = f"{CACHE_KEYS['SEARCH']}:{hash(str(search.dict()))}"
    
    # Check cache
    cached_results = cache_manager.get(cache_key_str) if cache_manager else None
    if cached_results:
        return [ProfileResponse(**r) for r in cached_results]
    
    # Build optimized query
    query = "SELECT * FROM profiles WHERE 1=1"
    params = []
    
    if search.query:
        if USE_POSTGRESQL:
            # Use full-text search for PostgreSQL
            query += " AND to_tsvector('english', full_name || ' ' || COALESCE(email, '') || ' ' || COALESCE(company, '')) @@ plainto_tsquery('english', ?)"
        else:
            query += " AND (full_name LIKE ? OR email LIKE ? OR company LIKE ?)"
            search_term = f"%{search.query}%"
            params.extend([search_term, search_term, search_term])
    
    # Apply filters
    if search.filters.get("country"):
        query += " AND country = ?"
        params.append(search.filters["country"])
    
    # Optimize query
    query = optimize_query(query, limit=search.limit, offset=search.offset)
    query += " ORDER BY profile_id DESC"
    
    # Execute
    db_context = get_read_db() if USE_POSTGRESQL else get_db()
    with db_context() as conn:
        cursor = conn.cursor()
        rows = cursor.execute(query, params).fetchall()
        
        results = [
            ProfileResponse(
                profile_id=row["profile_id"],
                full_name=row["full_name"],
                email=row["email"],
                phone=row["phone"],
                country=row["country"],
                job_title=row["job_title"],
                company=row["company"],
                linkedin_url=row["linkedin_url"],
                is_investor=bool(row["is_investor"]),
                investor_type=row["investor_type"],
                profile_completeness=row["profile_completeness"] or 0.0
            )
            for row in rows
        ]
    
    # Cache results
    if cache_manager:
        cache_manager.set(cache_key_str, [r.dict() for r in results], ttl=600)
    
    return results

# Include existing routers
try:
    from hybrid_api import router as hybrid_router
    app.include_router(hybrid_router)
except ImportError:
    pass

try:
    from intelligence_api import router as intelligence_router
    app.include_router(intelligence_router)
except ImportError:
    pass

try:
    from monitoring import get_metrics_endpoint
    @app.get("/metrics")
    async def prometheus_metrics():
        return get_metrics_endpoint()
except ImportError:
    pass

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app_enhanced:app",
        host="0.0.0.0",
        port=8000,
        workers=4,  # Multi-worker for performance
        log_level="info"
    )



