"""
Real-Time Data API Endpoints
Stream real-time data collection to frontend
"""

from fastapi import APIRouter, HTTPException, BackgroundTasks
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from typing import List, Optional
import asyncio
import json
from datetime import datetime
from realtime_data_fetcher import RealTimeDataFetcher
from people_profile_framework import PeopleDatabase
from company_data_framework import CompanyDatabase

router = APIRouter(prefix="/api/realtime", tags=["realtime"])

people_db = PeopleDatabase("global_people.db")
company_db = CompanyDatabase("global_companies.db")


class FetchRequest(BaseModel):
    query: str
    sources: Optional[List[str]] = None
    limit: Optional[int] = 100
    country: Optional[str] = None


class FetchResponse(BaseModel):
    status: str
    profiles_fetched: int
    elapsed_seconds: float
    sources: dict


@router.post("/fetch", response_model=FetchResponse)
async def fetch_real_time_data(request: FetchRequest, background_tasks: BackgroundTasks):
    """Fetch real-time data from multiple sources"""
    try:
        async with RealTimeDataFetcher(people_db, company_db) as fetcher:
            fetcher.stats['start_time'] = datetime.now().timestamp()
            
            if request.country:
                profiles = await fetcher.fetch_investors_real_time(
                    request.country,
                    limit=request.limit
                )
            else:
                profiles = await fetcher.fetch_from_multiple_sources(
                    request.query,
                    sources=request.sources or ['linkedin', 'crunchbase', 'github']
                )
            
            stats = fetcher.get_stats()
            
            return FetchResponse(
                status="success",
                profiles_fetched=stats['profiles_fetched'],
                elapsed_seconds=stats['elapsed_seconds'],
                sources=dict(stats['sources'])
            )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/stream")
async def stream_real_time_data(query: str, sources: str = None):
    """Stream real-time data collection (Server-Sent Events)"""
    
    async def generate():
        async with RealTimeDataFetcher(people_db, company_db) as fetcher:
            fetcher.stats['start_time'] = datetime.now().timestamp()
            
            source_list = sources.split(',') if sources else ['linkedin', 'crunchbase']
            
            # Stream updates as data is collected
            # Fetch in batches and stream
            all_profiles = await fetcher.fetch_from_multiple_sources(query, source_list)
            batch_size = 10
            
            for i in range(0, len(all_profiles), batch_size):
                batch = all_profiles[i:i+batch_size]
                yield f"data: {json.dumps({'type': 'batch', 'profiles': batch, 'count': len(batch)})}\n\n"
                await asyncio.sleep(0.1)  # Small delay for streaming
            
            # Final stats
            stats = fetcher.get_stats()
            yield f"data: {json.dumps({'type': 'complete', 'stats': stats})}\n\n"
    
    return StreamingResponse(generate(), media_type="text/event-stream")


@router.get("/status")
async def get_collection_status():
    """Get real-time collection status"""
    stats = people_db.get_statistics()
    return {
        "status": "active",
        "total_profiles": stats.get('total_profiles', 0),
        "last_updated": datetime.now().isoformat(),
        "database_size": "N/A"  # Could add actual size calculation
    }


@router.post("/start-continuous")
async def start_continuous_collection(countries: List[str] = None):
    """Start continuous real-time collection"""
    # This would start a background task
    # In production, use Celery or similar
    return {
        "status": "started",
        "message": "Continuous collection started",
        "countries": countries or ["United States", "India", "China"]
    }


@router.post("/stop-continuous")
async def stop_continuous_collection():
    """Stop continuous real-time collection"""
    return {
        "status": "stopped",
        "message": "Continuous collection stopped"
    }

