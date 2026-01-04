"""
Hybrid Data Collection API Endpoints
REST API for hybrid collector (real-time + comprehensive)
"""

from fastapi import APIRouter, HTTPException, BackgroundTasks
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from typing import List, Optional
import asyncio
import json
from datetime import datetime
import sys
import os

# Add parent directory to path for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

try:
    from hybrid_collector import HybridDataCollector
    from people_profile_framework import PeopleDatabase
    from company_data_framework import CompanyDatabase
    from monitoring import metrics_store
    import sys
    import os
    sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from real_data_collector import RealDataCollector
    HYBRID_AVAILABLE = True
    REAL_DATA_AVAILABLE = True
except ImportError as e:
    HYBRID_AVAILABLE = False
    REAL_DATA_AVAILABLE = False
    print(f"⚠ Hybrid collector not available: {e}")
    metrics_store = None
    RealDataCollector = None

router = APIRouter(prefix="/api/hybrid", tags=["hybrid"])

if HYBRID_AVAILABLE:
    # Use absolute paths - database files are in project root
    import os
    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    people_db_path = os.path.join(project_root, "global_people.db")
    company_db_path = os.path.join(project_root, "global_companies.db")
    people_db = PeopleDatabase(people_db_path)
    company_db = CompanyDatabase(company_db_path)


class HybridFetchRequest(BaseModel):
    query: str
    country: Optional[str] = None
    limit: Optional[int] = 1000
    focus: Optional[str] = "all"  # "investors", "all", or specific query


class HybridFetchResponse(BaseModel):
    status: str
    profiles_fetched: int
    sources_used: int
    elapsed_seconds: float
    country: Optional[str] = None


class HybridBatchRequest(BaseModel):
    countries: Optional[List[str]] = None  # None = all 195 countries
    focus: str = "investors"
    limit_per_country: int = 1000


@router.post("/fetch", response_model=HybridFetchResponse)
async def fetch_hybrid_data(request: HybridFetchRequest):
    """Fetch data using hybrid collector (comprehensive sources + async performance)"""
    if not HYBRID_AVAILABLE:
        raise HTTPException(status_code=503, detail="Hybrid collector not available")
    
    import time
    start_time = time.time()
    source = "hybrid"
    country = request.country or "global"
    
    try:
        # Use real data collector for actual data collection
        if REAL_DATA_AVAILABLE and RealDataCollector:
            async with RealDataCollector(people_db) as real_collector:
                # Fetch real data from public APIs
                profiles_data = await real_collector.fetch_from_public_apis(
                    request.query,
                    request.country,
                    request.limit
                )
                
                # Save to database
                saved = real_collector.save_profiles(profiles_data, request.country)
                
                elapsed = time.time() - start_time
                
                # Record metrics
                if metrics_store:
                    metrics_store.record_collection(
                        source="real_data",
                        country=country,
                        profiles=saved,
                        duration=elapsed,
                        status="success"
                    )
                    db_stats = people_db.get_statistics()
                    company_stats = company_db.get_statistics()
                    metrics_store.update_database_size(
                        db_stats.get('total_profiles', 0),
                        company_stats.get('total_companies', 0)
                    )
                
                return HybridFetchResponse(
                    status="success",
                    profiles_fetched=saved,
                    sources_used=len(real_collector.stats.get('sources_used', [])),
                    elapsed_seconds=elapsed,
                    country=request.country
                )
        else:
            # Fallback to hybrid collector
            async with HybridDataCollector(people_db, company_db) as collector:
                if request.country:
                    profiles = await collector.fetch_from_all_comprehensive_sources(
                        request.query,
                        request.country,
                        request.limit
                    )
                else:
                    profiles = await collector.fetch_from_all_comprehensive_sources(
                        request.query,
                        None,
                        request.limit
                    )
                
                elapsed = time.time() - start_time
                stats = collector.get_stats()
                
                # Record metrics
                if metrics_store:
                    metrics_store.record_collection(
                        source=source,
                        country=country,
                        profiles=len(profiles),
                        duration=elapsed,
                        status="success"
                    )
                    db_stats = people_db.get_statistics()
                    company_stats = company_db.get_statistics()
                    metrics_store.update_database_size(
                        db_stats.get('total_profiles', 0),
                        company_stats.get('total_companies', 0)
                    )
                
                return HybridFetchResponse(
                    status="success",
                    profiles_fetched=len(profiles),
                    sources_used=len(stats.get('sources', {})),
                    elapsed_seconds=elapsed,
                    country=request.country
                )
    except Exception as e:
        # Record error
        if metrics_store:
            metrics_store.record_collection(
                source=source,
                country=country,
                profiles=0,
                duration=time.time() - start_time,
                status="error"
            )
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/batch", response_model=dict)
async def batch_collect(request: HybridBatchRequest):
    """Batch collection for multiple countries"""
    if not HYBRID_AVAILABLE:
        raise HTTPException(status_code=503, detail="Hybrid collector not available")
    
    try:
        async with HybridDataCollector(people_db, company_db) as collector:
            if request.countries is None:
                # All 195 countries
                total = await collector.collect_for_all_countries(
                    request.focus,
                    request.limit_per_country
                )
                countries_processed = 195
            else:
                # Specific countries
                tasks = []
                for country in request.countries:
                    if request.focus == "investors":
                        tasks.append(collector.fetch_investors_real_time(country, request.limit_per_country))
                    else:
                        tasks.append(collector.fetch_from_all_comprehensive_sources(
                            request.focus, country, request.limit_per_country
                        ))
                
                results = await asyncio.gather(*tasks, return_exceptions=True)
                total = sum(len(r) if isinstance(r, list) else 0 for r in results)
                countries_processed = len(request.countries)
            
            return {
                "status": "success",
                "total_profiles": total,
                "countries_processed": countries_processed,
                "focus": request.focus
            }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/priority", response_model=dict)
async def collect_priority_countries(focus: str = "investors", limit: int = 5000):
    """Collect from priority countries (fast initial collection)"""
    if not HYBRID_AVAILABLE:
        raise HTTPException(status_code=503, detail="Hybrid collector not available")
    
    try:
        async with HybridDataCollector(people_db, company_db) as collector:
            total = await collector.collect_priority_countries(focus, limit)
            
            return {
                "status": "success",
                "total_profiles": total,
                "countries": 15,  # Priority countries
                "focus": focus
            }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/coverage")
async def get_source_coverage():
    """Get comprehensive source coverage statistics"""
    if not HYBRID_AVAILABLE:
        raise HTTPException(status_code=503, detail="Hybrid collector not available")
    
    try:
        async with HybridDataCollector(people_db, company_db) as collector:
            coverage = collector.get_source_coverage()
            return coverage
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/stats")
async def get_hybrid_stats():
    """Get hybrid collection statistics"""
    if not HYBRID_AVAILABLE:
        raise HTTPException(status_code=503, detail="Hybrid collector not available")
    
    try:
        # Get actual database statistics (this is the source of truth)
        db_stats = people_db.get_statistics()
        company_stats = company_db.get_statistics()
        
        # Get collection stats from collector (for runtime stats)
        try:
            async with HybridDataCollector(people_db, company_db) as collector:
                stats = collector.get_stats()
                coverage = collector.get_source_coverage()
        except:
            stats = {"profiles_fetched": 0, "companies_fetched": 0, "api_calls": 0, "errors": 0, "sources": {}}
            coverage = {}
        
        # Get monitoring metrics if available
        monitoring_stats = {}
        if metrics_store:
            try:
                monitoring_metrics = metrics_store.get_metrics(people_db, company_db)
                monitoring_stats = monitoring_metrics.get('collection_stats', {})
            except:
                pass
        
        # Use database stats as primary source (most accurate)
        combined_stats = {
            "profiles_fetched": db_stats.get('total_profiles', 0),  # Use database count
            "companies_fetched": company_stats.get('total_companies', 0),
            "api_calls": monitoring_stats.get('total_requests', stats.get('api_calls', 0)),
            "errors": monitoring_stats.get('total_errors', stats.get('errors', 0)),
            "sources": stats.get('sources', {}),
            "profiles_per_second": monitoring_stats.get('profiles_per_second', 0)
        }
        
        return {
            "collection_stats": combined_stats,
            "source_coverage": coverage,
            "database_stats": db_stats,  # This should show actual counts
            "monitoring_stats": monitoring_stats
        }
    except Exception as e:
        # Fallback to basic stats if there's an error
        import traceback
        print(f"Error in get_hybrid_stats: {e}")
        traceback.print_exc()
        return {
            "collection_stats": {"profiles_fetched": 0, "companies_fetched": 0, "api_calls": 0, "errors": 0, "sources": {}},
            "source_coverage": {},
            "database_stats": {"total_profiles": 0, "by_country": {}, "investors": 0, "founders": 0, "ceos": 0, "cfos": 0, "with_email": 0, "with_linkedin": 0},
            "monitoring_stats": {}
        }

