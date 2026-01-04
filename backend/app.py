"""
FastAPI Backend - World-Class SaaS Platform
REST API for 10B Profile Collection System
"""

from fastapi import FastAPI, HTTPException, Depends, Security, status, BackgroundTasks
from fastapi.security import APIKeyHeader, OAuth2PasswordBearer
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel, EmailStr
from typing import List, Optional, Dict, Any
from datetime import datetime, timedelta
import sqlite3
import hashlib
import json
from contextlib import contextmanager
import os

# Initialize FastAPI app
app = FastAPI(
    title="Consensus API - Global Profile Collection Platform",
    description="SaaS API for accessing 10 billion profiles and 359 million companies",
    version="1.0.0",
    docs_url="/api/docs",
    redoc_url="/api/redoc"
)

# CORS middleware for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# API Key Security
API_KEY_HEADER = APIKeyHeader(name="X-API-Key", auto_error=False)

# Database paths
PEOPLE_DB = "global_people.db"
COMPANIES_DB = "global_companies.db"

# Pydantic Models
class ProfileResponse(BaseModel):
    profile_id: str
    full_name: str
    email: Optional[str]
    phone: Optional[str]
    country: Optional[str]
    job_title: Optional[str]
    company: Optional[str]
    linkedin_url: Optional[str]
    is_investor: bool
    investor_type: Optional[str]
    profile_completeness: float

class CompanyResponse(BaseModel):
    company_id: str
    name: str
    country: str
    industry: str
    website: Optional[str]
    revenue: Optional[str]
    employees: Optional[int]
    founder_name: Optional[str]
    ceo_name: Optional[str]

class StatisticsResponse(BaseModel):
    total_profiles: int
    total_companies: int
    investors: int
    founders: int
    ceos: int
    cfos: int
    with_email: int
    with_linkedin: int
    by_country: Dict[str, int]
    by_industry: Dict[str, int]

class SearchRequest(BaseModel):
    query: str
    filters: Optional[Dict[str, Any]] = {}
    limit: int = 100
    offset: int = 0

class APIUsageResponse(BaseModel):
    api_key: str
    requests_today: int
    requests_month: int
    limit_month: int
    remaining: int

# API Key Management
class APIKeyManager:
    def __init__(self):
        # Look for API keys file in backend directory first, then root
        if os.path.exists("api_keys_saas.json"):
            self.keys_file = "api_keys_saas.json"
        elif os.path.exists("../api_keys_saas.json"):
            self.keys_file = "../api_keys_saas.json"
        else:
            self.keys_file = "api_keys_saas.json"
        self.load_keys()
    
    def load_keys(self):
        """Load API keys from file"""
        if os.path.exists(self.keys_file):
            with open(self.keys_file, 'r') as f:
                self.keys = json.load(f)
        else:
            self.keys = {}
            self.save_keys()
    
    def save_keys(self):
        """Save API keys to file"""
        with open(self.keys_file, 'w') as f:
            json.dump(self.keys, f, indent=2)
    
    def validate_key(self, api_key: str) -> bool:
        """Validate API key"""
        return api_key in self.keys
    
    def get_key_info(self, api_key: str) -> Dict:
        """Get API key information"""
        return self.keys.get(api_key, {})
    
    def increment_usage(self, api_key: str):
        """Increment API usage counter"""
        if api_key in self.keys:
            today = datetime.now().strftime("%Y-%m-%d")
            if 'usage' not in self.keys[api_key]:
                self.keys[api_key]['usage'] = {}
            if today not in self.keys[api_key]['usage']:
                self.keys[api_key]['usage'][today] = 0
            self.keys[api_key]['usage'][today] += 1
            self.save_keys()

api_key_manager = APIKeyManager()

# Dependency for API key authentication
async def verify_api_key(api_key: str = Security(API_KEY_HEADER)):
    if not api_key:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="API key required"
        )
    if not api_key_manager.validate_key(api_key):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid API key"
        )
    api_key_manager.increment_usage(api_key)
    return api_key

# Database helper
@contextmanager
def get_db(db_path: str):
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
    finally:
        conn.close()

# API Routes

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Consensus API - Global Profile Collection Platform",
        "version": "1.0.0",
        "docs": "/api/docs",
        "status": "operational"
    }

@app.get("/api/health")
async def health_check(api_key: Optional[str] = Security(API_KEY_HEADER)):
    """Health check endpoint - validates API key for login"""
    # If API key is provided, validate it
    authenticated = False
    if api_key:
        if api_key_manager.validate_key(api_key):
            authenticated = True
            api_key_manager.increment_usage(api_key)
    
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "databases": {
            "people": os.path.exists(PEOPLE_DB),
            "companies": os.path.exists(COMPANIES_DB)
        },
        "authenticated": authenticated
    }

@app.get("/api/statistics", response_model=StatisticsResponse)
async def get_statistics(api_key: str = Depends(verify_api_key)):
    """Get global statistics"""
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
    
    # Get people statistics
    if os.path.exists(PEOPLE_DB):
        with get_db(PEOPLE_DB) as conn:
            cursor = conn.cursor()
            stats["total_profiles"] = cursor.execute("SELECT COUNT(*) FROM profiles").fetchone()[0]
            stats["investors"] = cursor.execute("SELECT COUNT(*) FROM profiles WHERE is_investor = 1").fetchone()[0]
            stats["founders"] = cursor.execute("SELECT COUNT(*) FROM profiles WHERE is_founder = 1").fetchone()[0]
            stats["ceos"] = cursor.execute("SELECT COUNT(*) FROM profiles WHERE is_ceo = 1").fetchone()[0]
            stats["cfos"] = cursor.execute("SELECT COUNT(*) FROM profiles WHERE is_cfo = 1").fetchone()[0]
            stats["with_email"] = cursor.execute("SELECT COUNT(*) FROM profiles WHERE email IS NOT NULL").fetchone()[0]
            stats["with_linkedin"] = cursor.execute("SELECT COUNT(*) FROM profiles WHERE linkedin_url IS NOT NULL").fetchone()[0]
            
            # By country
            for row in cursor.execute("SELECT country, COUNT(*) as count FROM profiles WHERE country IS NOT NULL GROUP BY country"):
                stats["by_country"][row["country"]] = row["count"]
    
    # Get company statistics
    if os.path.exists(COMPANIES_DB):
        with get_db(COMPANIES_DB) as conn:
            cursor = conn.cursor()
            stats["total_companies"] = cursor.execute("SELECT COUNT(*) FROM companies").fetchone()[0]
            
            # By industry
            for row in cursor.execute("SELECT industry, COUNT(*) as count FROM companies WHERE industry IS NOT NULL GROUP BY industry"):
                stats["by_industry"][row["industry"]] = row["count"]
    
    return StatisticsResponse(**stats)

@app.get("/api/profiles/{profile_id}", response_model=ProfileResponse)
async def get_profile(profile_id: str, api_key: str = Depends(verify_api_key)):
    """Get profile by ID"""
    if not os.path.exists(PEOPLE_DB):
        raise HTTPException(status_code=404, detail="Database not found")
    
    with get_db(PEOPLE_DB) as conn:
        cursor = conn.cursor()
        row = cursor.execute(
            "SELECT * FROM profiles WHERE profile_id = ?", (profile_id,)
        ).fetchone()
        
        if not row:
            raise HTTPException(status_code=404, detail="Profile not found")
        
        return ProfileResponse(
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

@app.post("/api/profiles/search", response_model=List[ProfileResponse])
async def search_profiles(
    search: SearchRequest,
    api_key: str = Depends(verify_api_key)
):
    """Search profiles"""
    if not os.path.exists(PEOPLE_DB):
        return []
    
    with get_db(PEOPLE_DB) as conn:
        cursor = conn.cursor()
        
        # Build query
        query = "SELECT * FROM profiles WHERE 1=1"
        params = []
        
        if search.query:
            query += " AND (full_name LIKE ? OR email LIKE ? OR company LIKE ?)"
            search_term = f"%{search.query}%"
            params.extend([search_term, search_term, search_term])
        
        # Apply filters
        if search.filters.get("country"):
            query += " AND country = ?"
            params.append(search.filters["country"])
        
        if search.filters.get("is_investor") is not None:
            query += " AND is_investor = ?"
            params.append(1 if search.filters["is_investor"] else 0)
        
        if search.filters.get("industry"):
            query += " AND industry = ?"
            params.append(search.filters["industry"])
        
        # Order by most recent first, then limit
        # Use simple ordering that works with SQLite
        query += " ORDER BY profile_id DESC LIMIT ? OFFSET ?"
        params.extend([search.limit, search.offset])
        
        rows = cursor.execute(query, params).fetchall()
        
        return [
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

@app.get("/api/companies/{company_id}", response_model=CompanyResponse)
async def get_company(company_id: str, api_key: str = Depends(verify_api_key)):
    """Get company by ID"""
    if not os.path.exists(COMPANIES_DB):
        raise HTTPException(status_code=404, detail="Database not found")
    
    with get_db(COMPANIES_DB) as conn:
        cursor = conn.cursor()
        row = cursor.execute(
            "SELECT * FROM companies WHERE company_id = ?", (company_id,)
        ).fetchone()
        
        if not row:
            raise HTTPException(status_code=404, detail="Company not found")
        
        # Get founder, CEO, CFO
        founder = cursor.execute(
            "SELECT name FROM leadership WHERE company_id = ? AND role = 'Founder' LIMIT 1",
            (company_id,)
        ).fetchone()
        
        ceo = cursor.execute(
            "SELECT name FROM leadership WHERE company_id = ? AND role = 'CEO' LIMIT 1",
            (company_id,)
        ).fetchone()
        
        return CompanyResponse(
            company_id=row["company_id"],
            name=row["name"],
            country=row["country"],
            industry=row["industry"],
            website=row["website"],
            revenue=row["revenue"],
            employees=row["employees"],
            founder_name=founder["name"] if founder else None,
            ceo_name=ceo["name"] if ceo else None
        )

@app.post("/api/companies/search", response_model=List[CompanyResponse])
async def search_companies(
    search: SearchRequest,
    api_key: str = Depends(verify_api_key)
):
    """Search companies"""
    if not os.path.exists(COMPANIES_DB):
        return []
    
    with get_db(COMPANIES_DB) as conn:
        cursor = conn.cursor()
        
        query = "SELECT * FROM companies WHERE 1=1"
        params = []
        
        if search.query:
            query += " AND (name LIKE ? OR industry LIKE ?)"
            search_term = f"%{search.query}%"
            params.extend([search_term, search_term])
        
        if search.filters.get("country"):
            query += " AND country = ?"
            params.append(search.filters["country"])
        
        if search.filters.get("industry"):
            query += " AND industry = ?"
            params.append(search.filters["industry"])
        
        query += " LIMIT ? OFFSET ?"
        params.extend([search.limit, search.offset])
        
        rows = cursor.execute(query, params).fetchall()
        
        return [
            CompanyResponse(
                company_id=row["company_id"],
                name=row["name"],
                country=row["country"],
                industry=row["industry"],
                website=row["website"],
                revenue=row["revenue"],
                employees=row["employees"],
                founder_name=None,  # Would need join
                ceo_name=None
            )
            for row in rows
        ]

@app.get("/api/usage", response_model=APIUsageResponse)
async def get_api_usage(api_key: str = Depends(verify_api_key)):
    """Get API usage statistics"""
    key_info = api_key_manager.get_key_info(api_key)
    today = datetime.now().strftime("%Y-%m-%d")
    this_month = datetime.now().strftime("%Y-%m")
    
    requests_today = key_info.get("usage", {}).get(today, 0)
    requests_month = sum(
        count for date, count in key_info.get("usage", {}).items()
        if date.startswith(this_month)
    )
    
    limit_month = key_info.get("limit_month", 100000)
    remaining = max(0, limit_month - requests_month)
    
    return APIUsageResponse(
        api_key=api_key[:8] + "..." + api_key[-4:],  # Masked
        requests_today=requests_today,
        requests_month=requests_month,
        limit_month=limit_month,
        remaining=remaining
    )

@app.get("/api/countries")
async def get_countries(api_key: str = Depends(verify_api_key)):
    """Get list of countries with counts"""
    if not os.path.exists(PEOPLE_DB):
        return []
    
    with get_db(PEOPLE_DB) as conn:
        cursor = conn.cursor()
        rows = cursor.execute(
            "SELECT country, COUNT(*) as count FROM profiles WHERE country IS NOT NULL GROUP BY country ORDER BY count DESC"
        ).fetchall()
        
        return [{"country": row["country"], "count": row["count"]} for row in rows]

# Import real-time API (optional - only if realtime_api.py exists)
try:
    from realtime_api import router as realtime_router
    app.include_router(realtime_router)
    print("✓ Real-time API endpoints loaded")
except ImportError:
    print("⚠ Real-time API not available (realtime_api.py not found)")

# Import hybrid API (optional - only if hybrid_api.py exists)
try:
    from hybrid_api import router as hybrid_router
    app.include_router(hybrid_router)
    print("✓ Hybrid API endpoints loaded")
except ImportError:
    print("⚠ Hybrid API not available (hybrid_api.py not found)")

# Import intelligence API (optional - only if intelligence_api.py exists)
try:
    from intelligence_api import router as intelligence_router
    app.include_router(intelligence_router)
    print("✓ Intelligence API endpoints loaded")
except ImportError as e:
    print(f"⚠ Intelligence API not available: {e}")

# Import enhanced collection API
try:
    from enhanced_collection_api import router as collection_router
    app.include_router(collection_router)
    print("✓ Enhanced Collection API endpoints loaded")
except ImportError as e:
    print(f"⚠ Enhanced Collection API not available: {e}")

# Import monitoring (Prometheus metrics)
try:
    from monitoring import metrics_store, get_metrics_endpoint, get_custom_metrics_endpoint
    
    @app.get("/metrics", tags=["monitoring"])
    async def prometheus_metrics():
        """Prometheus metrics endpoint"""
        return get_metrics_endpoint()
    
    @app.get("/api/monitoring/metrics", tags=["monitoring"])
    async def custom_metrics():
        """Custom metrics endpoint (JSON)"""
        # Get database stats
        try:
            from people_profile_framework import PeopleDatabase
            from company_data_framework import CompanyDatabase
            people_db = PeopleDatabase(PEOPLE_DB)
            company_db = CompanyDatabase(COMPANIES_DB)
            return metrics_store.get_metrics(people_db, company_db)
        except:
            return get_custom_metrics_endpoint()
    
    print("✓ Monitoring system loaded (Prometheus + Custom metrics)")
except ImportError as e:
    print(f"⚠ Monitoring not available: {e}")

# Industries endpoint
@app.get("/api/industries")
async def get_industries(api_key: str = Depends(verify_api_key)):
    """Get all industries from enhanced_industries.json"""
    try:
        # Try current directory first, then parent
        industries_file = "enhanced_industries.json"
        if not os.path.exists(industries_file):
            industries_file = "../enhanced_industries.json"
        
        if os.path.exists(industries_file):
            with open(industries_file, 'r') as f:
                industries_data = json.load(f)
            
            # Format for frontend
            industries_list = []
            for industry, data in industries_data.items():
                industries_list.append({
                    "name": industry,
                    "subindustries": data.get("subindustries", []),
                    "countries": data.get("countries", "All 195 countries")
                })
            
            return {
                "industries": industries_list,
                "total": len(industries_list)
            }
        else:
            return {
                "industries": [],
                "total": 0,
                "error": "enhanced_industries.json not found"
            }
    except Exception as e:
        return {
            "industries": [],
            "total": 0,
            "error": str(e)
        }

# Free Industry Collector Control Endpoints
import subprocess
import signal

collector_process = None

@app.post("/api/collection/start")
async def start_collection(
    background_tasks: BackgroundTasks,
    max_industries: int = 2,
    profiles_per_combo: int = 3,
    max_subindustries: int = 5,
    max_countries: int = 3,
    process_all: bool = False,
    api_key: str = Depends(verify_api_key)
):
    """Start free industry-based collection"""
    global collector_process
    
    if collector_process and collector_process.poll() is None:
        return {
            "status": "already_running",
            "message": "Collector is already running",
            "pid": collector_process.pid
        }
    
    try:
        # Clear previous log file
        log_file = "/tmp/collection_progress.log"
        with open(log_file, 'w') as f:
            f.write(f"=== Collection Started at {datetime.now().isoformat()} ===\n")
        
        # Build command with arguments
        cmd = [
            "python3", "-u",  # -u for unbuffered output
            "free_industry_collector.py",
            "--industries", str(max_industries),
            "--profiles", str(profiles_per_combo),
            "--subindustries", str(max_subindustries),
            "--countries", str(max_countries)
        ]
        
        # If process_all is True, add the --all flag
        if process_all:
            cmd.append("--all")
        
        # Start collector as subprocess with output to log file
        log_handle = open(log_file, 'a')
        collector_process = subprocess.Popen(
            cmd,
            stdout=log_handle,
            stderr=subprocess.STDOUT,
            cwd="..",
            bufsize=1  # Line buffered
        )
        
        return {
            "status": "started",
            "message": f"Collection started - {'ALL industries' if process_all else f'{max_industries} industries'}",
            "pid": collector_process.pid,
            "config": {
                "max_industries": max_industries if not process_all else "ALL",
                "profiles_per_combo": profiles_per_combo,
                "max_subindustries": max_subindustries if not process_all else "ALL",
                "max_countries": max_countries if not process_all else "ALL",
                "process_all": process_all
            }
        }
    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }

@app.post("/api/collection/stop")
async def stop_collection(api_key: str = Depends(verify_api_key)):
    """Stop running collection"""
    global collector_process
    
    if not collector_process or collector_process.poll() is not None:
        return {
            "status": "not_running",
            "message": "No collector is currently running"
        }
    
    try:
        collector_process.terminate()
        collector_process.wait(timeout=5)
        collector_process = None
        
        return {
            "status": "stopped",
            "message": "Collection stopped successfully"
        }
    except Exception as e:
        # Force kill if terminate doesn't work
        try:
            collector_process.kill()
            collector_process = None
        except:
            pass
        return {
            "status": "stopped",
            "message": "Collection stopped (forced)"
        }

@app.get("/api/collection/status")
async def get_collection_status(api_key: str = Depends(verify_api_key)):
    """Get current collection status"""
    global collector_process
    
    is_running = collector_process and collector_process.poll() is None
    
    # Get database stats
    try:
        with get_db(PEOPLE_DB) as conn:
            cursor = conn.cursor()
            total = cursor.execute("SELECT COUNT(*) FROM profiles").fetchone()[0]
            recent = cursor.execute(
                "SELECT COUNT(*) FROM profiles WHERE last_updated >= datetime('now', '-1 hour')"
            ).fetchone()[0]
            
            return {
                "status": "running" if is_running else "stopped",
                "is_running": is_running,
                "pid": collector_process.pid if is_running else None,
                "database": {
                    "total_profiles": total,
                    "collected_last_hour": recent
                }
            }
    except Exception as e:
        return {
            "status": "running" if is_running else "stopped",
            "is_running": is_running,
            "pid": collector_process.pid if is_running else None,
            "error": str(e)
        }

# Log file for collection progress
COLLECTION_LOG_FILE = "/tmp/collection_progress.log"

@app.get("/api/collection/logs")
async def get_collection_logs(lines: int = 50, api_key: str = Depends(verify_api_key)):
    """Get recent collection logs"""
    try:
        if os.path.exists(COLLECTION_LOG_FILE):
            with open(COLLECTION_LOG_FILE, 'r') as f:
                all_lines = f.readlines()
                recent_lines = all_lines[-lines:] if len(all_lines) > lines else all_lines
                return {
                    "logs": [line.strip() for line in recent_lines],
                    "total_lines": len(all_lines)
                }
        return {"logs": [], "total_lines": 0}
    except Exception as e:
        return {"logs": [], "error": str(e)}

if __name__ == "__main__":
    import uvicorn
    print("=" * 80)
    print("Starting Consensus API Backend...")
    print("=" * 80)
    print("Backend URL: http://localhost:8004")
    print("API Docs: http://localhost:8004/api/docs")
    print("Press Ctrl+C to stop")
    print("=" * 80)
    uvicorn.run(app, host="0.0.0.0", port=8004, log_level="info")

