"""
Intelligence API Endpoints
FastAPI router for intelligence analysis features
"""

from fastapi import APIRouter, Depends, HTTPException, Security
from fastapi.security import APIKeyHeader
from typing import List, Dict, Optional
from pydantic import BaseModel
import os
import sys

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from intelligence_analysis import LinkAnalysis
from threat_intelligence import ThreatIntelligence
from geospatial_intelligence import GeospatialIntelligence
from predictive_analytics import PredictiveAnalytics
from sentiment_analysis import SentimentAnalysis
from financial_intelligence import FinancialIntelligence
from security_classification import SecurityClassification, SecurityLevel
from secure_collaboration import SecureCollaboration
from counter_terrorism import CounterTerrorismIntelligence
from cyber_intelligence import CyberIntelligence
from intelligence_reports import IntelligenceReports

router = APIRouter(prefix="/api/intelligence", tags=["Intelligence"])

API_KEY_HEADER = APIKeyHeader(name="X-API-Key", auto_error=False)

# Pydantic models
class RelationshipRequest(BaseModel):
    source_type: str
    source_data: Dict
    target_type: str
    target_data: Dict
    relationship_type: str
    weight: float = 1.0

class ThreatScanRequest(BaseModel):
    limit: int = 1000
    use_ml: bool = True

class GeographicAnalysisRequest(BaseModel):
    country: Optional[str] = None
    limit: int = 10000

# Initialize intelligence systems
link_analyzer = LinkAnalysis()
threat_intel = ThreatIntelligence()
geo_intel = GeospatialIntelligence()
predictive = PredictiveAnalytics()
sentiment = SentimentAnalysis()
financial = FinancialIntelligence()
security = SecurityClassification()
collaboration = SecureCollaboration()
counter_terrorism = CounterTerrorismIntelligence()
cyber = CyberIntelligence()
reports = IntelligenceReports()

@router.get("/link-analysis/build-graph")
async def build_relationship_graph(api_key: str = Security(API_KEY_HEADER)):
    """Build relationship graph from databases"""
    try:
        relationships = link_analyzer.build_relationships_from_database()
        return {
            "status": "success",
            "relationships_created": relationships,
            "message": "Relationship graph built successfully"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/link-analysis/entity/{entity_id}/relationships")
async def get_entity_relationships(entity_id: str, limit: int = 50, api_key: str = Security(API_KEY_HEADER)):
    """Get all relationships for an entity"""
    try:
        relationships = link_analyzer.get_entity_relationships(entity_id, limit)
        return {
            "entity_id": entity_id,
            "relationships": relationships,
            "count": len(relationships)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/link-analysis/entity/{entity_id}/centrality")
async def get_entity_centrality(entity_id: str, api_key: str = Security(API_KEY_HEADER)):
    """Get network centrality metrics for an entity"""
    try:
        centrality = link_analyzer.get_network_centrality(entity_id)
        return {
            "entity_id": entity_id,
            "centrality": centrality
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/link-analysis/path/{source_id}/{target_id}")
async def find_path(source_id: str, target_id: str, max_depth: int = 5, api_key: str = Security(API_KEY_HEADER)):
    """Find shortest path between two entities"""
    try:
        path = link_analyzer.find_shortest_path(source_id, target_id, max_depth)
        return {
            "source_id": source_id,
            "target_id": target_id,
            "path": path,
            "path_length": len(path)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/link-analysis/communities")
async def detect_communities(min_size: int = 3, api_key: str = Security(API_KEY_HEADER)):
    """Detect communities in the network"""
    try:
        communities = link_analyzer.detect_communities(min_size)
        return {
            "communities": communities,
            "count": len(communities)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/threat-intelligence/scan")
async def scan_for_threats(request: ThreatScanRequest, api_key: str = Security(API_KEY_HEADER)):
    """Scan database for threats"""
    try:
        threat_summary = threat_intel.scan_database_for_threats(limit=request.limit)
        return threat_summary
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/threat-intelligence/assess")
async def assess_threat(profile_data: Dict, api_key: str = Security(API_KEY_HEADER)):
    """Assess threat level for a profile"""
    try:
        risk_assessment = threat_intel.calculate_risk_score(profile_data)
        return risk_assessment
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/threat-intelligence/report")
async def generate_threat_report(api_key: str = Security(API_KEY_HEADER)):
    """Generate threat intelligence report"""
    try:
        threat_summary = threat_intel.scan_database_for_threats()
        report = threat_intel.generate_threat_report(threat_summary)
        return {
            "report": report,
            "summary": threat_summary
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/geospatial/distribution")
async def get_geographic_distribution(limit: int = 10000, api_key: str = Security(API_KEY_HEADER)):
    """Get geographic distribution of profiles"""
    try:
        distribution = geo_intel.analyze_geographic_distribution(limit)
        return distribution
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/geospatial/threats/{country}")
async def get_regional_threats(country: str, api_key: str = Security(API_KEY_HEADER)):
    """Get regional threat assessment for a country"""
    try:
        threats = geo_intel.detect_regional_threats(country)
        return threats
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/geospatial/heatmap")
async def get_heatmap_data(limit: int = 1000, api_key: str = Security(API_KEY_HEADER)):
    """Get data for geographic heatmap"""
    try:
        heatmap_data = geo_intel.create_geographic_heatmap_data(limit)
        return {
            "heatmap_data": heatmap_data,
            "count": len(heatmap_data)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/geospatial/cross-border")
async def get_cross_border_analysis(api_key: str = Security(API_KEY_HEADER)):
    """Analyze cross-border connections"""
    try:
        analysis = geo_intel.analyze_cross_border_connections()
        return analysis
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/geospatial/report")
async def generate_geographic_report(api_key: str = Security(API_KEY_HEADER)):
    """Generate geographic intelligence report"""
    try:
        report = geo_intel.generate_geographic_intelligence_report()
        return {"report": report}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# Predictive Analytics Endpoints
@router.post("/predictive/investment")
async def predict_investment(profile_data: Dict, days_ahead: int = 30, api_key: str = Security(API_KEY_HEADER)):
    """Predict investment activity"""
    try:
        prediction = predictive.predict_investment_activity(profile_data, days_ahead)
        return prediction
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/predictive/risk-events")
async def predict_risk_events(profile_data: Dict, days_ahead: int = 30, api_key: str = Security(API_KEY_HEADER)):
    """Predict risk events"""
    try:
        prediction = predictive.predict_risk_events(profile_data, days_ahead)
        return prediction
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/predictive/forecast/{metric}")
async def forecast_trends(metric: str, days: int = 30, api_key: str = Security(API_KEY_HEADER)):
    """Forecast trends"""
    try:
        forecast = predictive.forecast_trends(metric, days)
        return forecast
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# Sentiment Analysis Endpoints
@router.post("/sentiment/analyze")
async def analyze_sentiment(text: str, api_key: str = Security(API_KEY_HEADER)):
    """Analyze sentiment of text"""
    try:
        sentiment_result = sentiment.analyze_sentiment(text)
        return sentiment_result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/sentiment/behavioral")
async def analyze_behavior(profile_data: Dict, api_key: str = Security(API_KEY_HEADER)):
    """Analyze behavioral patterns"""
    try:
        behavior = sentiment.analyze_behavioral_patterns(profile_data)
        return behavior
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/sentiment/influence")
async def calculate_influence(profile_data: Dict, connections: Optional[int] = None, api_key: str = Security(API_KEY_HEADER)):
    """Calculate influence score"""
    try:
        influence = sentiment.calculate_influence_score(profile_data, connections)
        return influence
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# Financial Intelligence Endpoints
@router.get("/financial/analysis/{profile_id}")
async def analyze_financial(profile_id: str, api_key: str = Security(API_KEY_HEADER)):
    """Analyze financial patterns"""
    try:
        analysis = financial.analyze_investment_patterns(profile_id)
        return analysis
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/financial/network/{profile_id}")
async def get_financial_network(profile_id: str, depth: int = 2, api_key: str = Security(API_KEY_HEADER)):
    """Get financial network"""
    try:
        network = financial.map_financial_network(profile_id, depth)
        return network
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/financial/ml-detection/{profile_id}")
async def detect_money_laundering(profile_id: str, api_key: str = Security(API_KEY_HEADER)):
    """Detect money laundering patterns"""
    try:
        patterns = financial.detect_money_laundering_patterns(profile_id)
        return patterns
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# Security Classification Endpoints
@router.post("/security/classify")
async def classify_data(data_id: str, data_type: str, classification: str, api_key: str = Security(API_KEY_HEADER)):
    """Classify data with security level"""
    try:
        sec_level = SecurityLevel[classification.upper()]
        result = security.classify_data(data_id, data_type, sec_level)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/security/audit-log")
async def get_audit_log(limit: int = 100, api_key: str = Security(API_KEY_HEADER)):
    """Get audit log"""
    try:
        log = security.get_audit_log(limit)
        return {"audit_log": log, "count": len(log)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# Counter-Terrorism Endpoints
@router.post("/counter-terrorism/check")
async def check_watchlist(profile_data: Dict, api_key: str = Security(API_KEY_HEADER)):
    """Check watchlist match"""
    try:
        match = counter_terrorism.check_watchlist_match(profile_data)
        return match
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/counter-terrorism/radicalization")
async def detect_radicalization(profile_data: Dict, api_key: str = Security(API_KEY_HEADER)):
    """Detect radicalization indicators"""
    try:
        indicators = counter_terrorism.detect_radicalization_indicators(profile_data)
        return indicators
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# Cyber Intelligence Endpoints
@router.post("/cyber/footprint")
async def analyze_digital_footprint(profile_data: Dict, api_key: str = Security(API_KEY_HEADER)):
    """Analyze digital footprint"""
    try:
        footprint = cyber.analyze_digital_footprint(profile_data)
        return footprint
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/cyber/threats")
async def detect_cyber_threats(profile_data: Dict, api_key: str = Security(API_KEY_HEADER)):
    """Detect cyber threats"""
    try:
        threats = cyber.detect_cyber_threats(profile_data)
        return threats
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# Intelligence Reports Endpoints
@router.post("/reports/generate")
async def generate_intelligence_report(report_type: str, data: Dict, api_key: str = Security(API_KEY_HEADER)):
    """Generate intelligence report"""
    try:
        report = reports.generate_report(report_type, data)
        return {"report": report}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

