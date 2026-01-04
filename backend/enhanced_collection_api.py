"""
Enhanced Collection API
Massive data collection to match/exceed competitors
"""

from fastapi import APIRouter, Depends, HTTPException, Security
from fastapi.security import APIKeyHeader
from pydantic import BaseModel
from typing import List, Optional, Dict
import asyncio
import sys
import os
import time

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

router = APIRouter(prefix="/api/collection", tags=["Collection"])

API_KEY_HEADER = APIKeyHeader(name="X-API-Key", auto_error=False)

class MassiveCollectionRequest(BaseModel):
    countries: Optional[List[str]] = None
    queries: Optional[List[str]] = None
    limit_per_query: int = 100
    focus: str = "all"  # investors, executives, all

class CollectionStatusResponse(BaseModel):
    status: str
    total_collected: int
    countries_processed: int
    queries_processed: int
    current_country: Optional[str]
    current_query: Optional[str]
    profiles_per_minute: float

# Global collection status
collection_status = {
    "running": False,
    "total_collected": 0,
    "countries_processed": 0,
    "queries_processed": 0,
    "current_country": None,
    "current_query": None,
    "start_time": None
}

@router.post("/massive/start")
async def start_massive_collection(
    request: MassiveCollectionRequest,
    api_key: str = Security(API_KEY_HEADER)
):
    """Start massive data collection from public sources"""
    if collection_status["running"]:
        raise HTTPException(status_code=400, detail="Collection already running")
    
    try:
        from real_data_collector import RealDataCollector
        from people_profile_framework import PeopleDatabase
        
        # Default countries (priority like competitors)
        countries = request.countries or [
            "United States", "China", "United Kingdom", "Germany", "France",
            "Japan", "India", "Canada", "Australia", "Brazil", "Russia",
            "South Korea", "Italy", "Spain", "Mexico", "Indonesia"
        ]
        
        # Default queries
        queries = request.queries or [
            "investor", "CEO", "founder", "executive", "director",
            "manager", "professional", "developer"
        ]
        
        # Initialize
        people_db = PeopleDatabase("global_people.db")
        collector = RealDataCollector("global_people.db")
        
        # Start collection in background
        collection_status["running"] = True
        collection_status["total_collected"] = 0
        collection_status["countries_processed"] = 0
        collection_status["queries_processed"] = 0
        collection_status["start_time"] = time.time()
        
        async def collect_background():
            total = 0
            for country in countries:
                collection_status["current_country"] = country
                for query in queries:
                    collection_status["current_query"] = query
                    try:
                        profiles = await collector.fetch_from_public_apis(
                            query=query,
                            country=country,
                            limit=request.limit_per_query
                        )
                        if profiles:
                            saved = collector.save_profiles(profiles, country)
                            total += saved
                            collection_status["total_collected"] = total
                            collection_status["queries_processed"] += 1
                        await asyncio.sleep(1)  # Rate limiting
                    except Exception as e:
                        print(f"Error collecting {query} in {country}: {e}")
                        continue
                collection_status["countries_processed"] += 1
            collection_status["running"] = False
        
        # Run in background
        asyncio.create_task(collect_background())
        
        return {
            "status": "started",
            "message": f"Collection started for {len(countries)} countries, {len(queries)} queries",
            "estimated_time_minutes": len(countries) * len(queries) * 2
        }
    except Exception as e:
        collection_status["running"] = False
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/massive/status")
async def get_collection_status(api_key: str = Security(API_KEY_HEADER)):
    """Get massive collection status"""
    if collection_status["start_time"]:
        elapsed = time.time() - collection_status["start_time"]
        profiles_per_minute = (collection_status["total_collected"] / elapsed * 60) if elapsed > 0 else 0
    else:
        profiles_per_minute = 0
    
    return CollectionStatusResponse(
        status="running" if collection_status["running"] else "idle",
        total_collected=collection_status["total_collected"],
        countries_processed=collection_status["countries_processed"],
        queries_processed=collection_status["queries_processed"],
        current_country=collection_status["current_country"],
        current_query=collection_status["current_query"],
        profiles_per_minute=profiles_per_minute
    )

@router.post("/massive/stop")
async def stop_massive_collection(api_key: str = Security(API_KEY_HEADER)):
    """Stop massive collection"""
    collection_status["running"] = False
    return {"status": "stopped", "message": "Collection stopped"}

