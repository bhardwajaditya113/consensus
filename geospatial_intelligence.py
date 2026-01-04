"""
Geospatial Intelligence (GIS) Module
World-Class Intelligence Consensus System
"""

import sqlite3
from typing import List, Dict, Optional, Tuple
from collections import defaultdict
import json

try:
    from geopy.geocoders import Nominatim
    from geopy.exc import GeocoderTimedOut, GeocoderServiceError
    GEOPY_AVAILABLE = True
except ImportError:
    GEOPY_AVAILABLE = False
    print("⚠️  Geopy not installed. Location mapping limited. Install: pip install geopy")


class GeospatialIntelligence:
    """
    Geospatial Intelligence System
    Maps locations, analyzes geographic patterns, detects regional threats
    """
    
    def __init__(self, people_db_path: str = "global_people.db",
                 companies_db_path: str = "global_companies.db"):
        self.people_db = people_db_path
        self.companies_db = companies_db_path
        self.geopy_available = GEOPY_AVAILABLE
        
        if self.geopy_available:
            self.geolocator = Nominatim(user_agent="consensus_intelligence_system")
            self.geocoding_cache = {}
        
        # Geographic risk zones
        self.risk_zones = {
            "CRITICAL": ["IR", "KP", "SY", "AF", "IQ", "YE", "SO"],
            "HIGH": ["RU", "VE", "CU", "LY", "SD"],
            "MEDIUM": ["CN", "PK", "BD", "NG"],
            "LOW": []
        }
    
    def geocode_location(self, address: str, city: str = "", country: str = "") -> Optional[Dict]:
        """Convert address to coordinates"""
        if not address and not city and not country:
            return None
        
        # Build search string
        search_string = f"{address}, {city}, {country}".strip(", ")
        
        # Check cache
        if search_string in self.geocoding_cache:
            return self.geocoding_cache[search_string]
        
        if self.geopy_available:
            try:
                location = self.geolocator.geocode(search_string, timeout=10)
                if location:
                    result = {
                        "latitude": location.latitude,
                        "longitude": location.longitude,
                        "address": location.address,
                        "raw": search_string
                    }
                    self.geocoding_cache[search_string] = result
                    return result
            except (GeocoderTimedOut, GeocoderServiceError) as e:
                print(f"Geocoding error for {search_string}: {e}")
        
        return None
    
    def get_location_from_profile(self, profile: Dict) -> Optional[Dict]:
        """Extract location from profile data"""
        address = profile.get("address", "")
        city = profile.get("city", "")
        country = profile.get("country", "")
        
        return self.geocode_location(address, city, country)
    
    def analyze_geographic_distribution(self, limit: int = 10000) -> Dict:
        """Analyze geographic distribution of profiles"""
        print("🗺️  Analyzing geographic distribution...")
        
        conn = sqlite3.connect(self.people_db)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        cursor.execute(f"SELECT country, city, COUNT(*) as count FROM profiles WHERE country IS NOT NULL GROUP BY country, city LIMIT {limit}")
        results = cursor.fetchall()
        
        conn.close()
        
        # Aggregate by country
        country_distribution = defaultdict(int)
        city_distribution = defaultdict(int)
        locations = []
        
        for row in results:
            country = row["country"]
            city = row["city"] or ""
            count = row["count"]
            
            country_distribution[country] += count
            if city:
                city_distribution[f"{city}, {country}"] += count
            
            locations.append({
                "country": country,
                "city": city,
                "count": count
            })
        
        # Get top countries
        top_countries = sorted(country_distribution.items(), key=lambda x: x[1], reverse=True)[:20]
        top_cities = sorted(city_distribution.items(), key=lambda x: x[1], reverse=True)[:20]
        
        return {
            "total_locations": len(locations),
            "country_distribution": dict(country_distribution),
            "city_distribution": dict(city_distribution),
            "top_countries": [{"country": c, "count": count} for c, count in top_countries],
            "top_cities": [{"city": c, "count": count} for c, count in top_cities],
            "locations": locations[:100]  # Limit for response
        }
    
    def detect_regional_threats(self, country: str) -> Dict:
        """Detect regional threats for a specific country"""
        # Get country code
        country_code = self._get_country_code(country)
        
        # Determine risk level
        risk_level = "LOW"
        for level, codes in self.risk_zones.items():
            if country_code in codes:
                risk_level = level
                break
        
        # Get profiles from this country
        conn = sqlite3.connect(self.people_db)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        cursor.execute("SELECT COUNT(*) as count FROM profiles WHERE country = ?", (country,))
        total_profiles = cursor.fetchone()["count"]
        
        cursor.execute("""
            SELECT COUNT(*) as count 
            FROM profiles 
            WHERE country = ? AND (is_investor = 1 OR is_founder = 1 OR is_ceo = 1)
        """, (country,))
        high_value_profiles = cursor.fetchone()["count"]
        
        conn.close()
        
        return {
            "country": country,
            "country_code": country_code,
            "risk_level": risk_level,
            "total_profiles": total_profiles,
            "high_value_profiles": high_value_profiles,
            "risk_factors": self._get_risk_factors(country_code, risk_level)
        }
    
    def _get_risk_factors(self, country_code: str, risk_level: str) -> List[str]:
        """Get risk factors for a country"""
        factors = []
        
        if risk_level in ["CRITICAL", "HIGH"]:
            factors.append("Sanctioned or high-risk jurisdiction")
            factors.append("Potential security concerns")
        
        if country_code in ["IR", "KP", "SY"]:
            factors.append("International sanctions")
        
        if country_code in ["AF", "IQ", "YE", "SO"]:
            factors.append("Active conflict zone")
        
        return factors
    
    def _get_country_code(self, country_name: str) -> str:
        """Convert country name to ISO code (simplified)"""
        country_map = {
            "united states": "US", "usa": "US", "united states of america": "US",
            "iran": "IR", "north korea": "KP", "syria": "SY",
            "cuba": "CU", "venezuela": "VE", "russia": "RU",
            "afghanistan": "AF", "iraq": "IQ", "yemen": "YE", "somalia": "SO",
            "china": "CN", "pakistan": "PK", "bangladesh": "BD", "nigeria": "NG",
            "libya": "LY", "sudan": "SD"
        }
        return country_map.get(country_name.lower(), "")
    
    def create_geographic_heatmap_data(self, limit: int = 1000) -> List[Dict]:
        """Create data for geographic heatmap visualization"""
        print("🔥 Creating geographic heatmap data...")
        
        conn = sqlite3.connect(self.people_db)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        # Get profiles with location data
        cursor.execute(f"""
            SELECT country, city, address, COUNT(*) as count
            FROM profiles
            WHERE country IS NOT NULL
            GROUP BY country, city, address
            LIMIT {limit}
        """)
        
        heatmap_data = []
        for row in cursor.fetchall():
            location = self.geocode_location(
                row["address"] or "",
                row["city"] or "",
                row["country"] or ""
            )
            
            if location:
                heatmap_data.append({
                    "latitude": location["latitude"],
                    "longitude": location["longitude"],
                    "count": row["count"],
                    "country": row["country"],
                    "city": row["city"]
                })
        
        conn.close()
        
        return heatmap_data
    
    def analyze_cross_border_connections(self) -> Dict:
        """Analyze cross-border connections and relationships"""
        print("🌍 Analyzing cross-border connections...")
        
        conn = sqlite3.connect(self.people_db)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        # Get people with companies in different countries
        cursor.execute("""
            SELECT 
                p.country as person_country,
                p.company,
                COUNT(*) as count
            FROM profiles p
            WHERE p.country IS NOT NULL AND p.company IS NOT NULL
            GROUP BY p.country, p.company
        """)
        
        cross_border = defaultdict(int)
        for row in cursor.fetchall():
            person_country = row["person_country"]
            company = row["company"]
            
            # Check if company is in different country (simplified)
            # In real system, would check company database
            cross_border[person_country] += row["count"]
        
        conn.close()
        
        return {
            "cross_border_connections": dict(cross_border),
            "total_connections": sum(cross_border.values())
        }
    
    def generate_geographic_intelligence_report(self) -> str:
        """Generate comprehensive geographic intelligence report"""
        distribution = self.analyze_geographic_distribution()
        cross_border = self.analyze_cross_border_connections()
        
        report = f"""
================================================================================
GEOSPATIAL INTELLIGENCE REPORT
Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
================================================================================

GEOGRAPHIC DISTRIBUTION:
------------------------
Total Locations: {distribution['total_locations']:,}
Countries Covered: {len(distribution['country_distribution']):,}

TOP 10 COUNTRIES:
"""
        for i, country_data in enumerate(distribution['top_countries'][:10], 1):
            report += f"  {i}. {country_data['country']}: {country_data['count']:,} profiles\n"
        
        report += f"\nCROSS-BORDER ANALYSIS:\n----------------------\n"
        report += f"Total Cross-Border Connections: {cross_border['total_connections']:,}\n"
        
        return report


if __name__ == "__main__":
    from datetime import datetime
    
    # Test the geospatial intelligence system
    print("=" * 80)
    print("GEOSPATIAL INTELLIGENCE (GIS) SYSTEM")
    print("=" * 80)
    
    geo_intel = GeospatialIntelligence()
    
    # Analyze geographic distribution
    distribution = geo_intel.analyze_geographic_distribution(limit=100)
    
    print(f"\n✅ Geographic analysis complete:")
    print(f"  • Locations: {distribution['total_locations']:,}")
    print(f"  • Countries: {len(distribution['country_distribution']):,}")
    print(f"\nTop 5 Countries:")
    for i, country_data in enumerate(distribution['top_countries'][:5], 1):
        print(f"  {i}. {country_data['country']}: {country_data['count']:,} profiles")
    
    # Generate report
    report = geo_intel.generate_geographic_intelligence_report()
    print(report)
    
    print("\n✅ Geospatial intelligence system ready!")




