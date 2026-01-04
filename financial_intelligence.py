"""
Financial Intelligence (FININT) Module
World-Class Intelligence Consensus System
"""

import sqlite3
from typing import List, Dict, Optional, Tuple
from datetime import datetime
from collections import defaultdict
import json

class FinancialIntelligence:
    """
    Financial Intelligence System
    Analyzes investment patterns, financial networks, and money flows
    """
    
    def __init__(self, people_db_path: str = "global_people.db",
                 companies_db_path: str = "global_companies.db"):
        self.people_db = people_db_path
        self.companies_db = companies_db_path
    
    def analyze_investment_patterns(self, profile_id: str) -> Dict:
        """Analyze investment patterns for a profile"""
        conn = sqlite3.connect(self.people_db)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        # Get investment portfolio
        cursor.execute("""
            SELECT * FROM investment_portfolio
            WHERE profile_id = ?
            ORDER BY investment_date DESC
        """, (profile_id,))
        
        investments = [dict(row) for row in cursor.fetchall()]
        conn.close()
        
        if not investments:
            return {
                "profile_id": profile_id,
                "total_investments": 0,
                "total_amount": 0,
                "patterns": {},
                "risk_level": "UNKNOWN"
            }
        
        # Calculate statistics
        total_investments = len(investments)
        total_amount = sum(float(inv.get("investment_amount", 0) or 0) for inv in investments)
        avg_amount = total_amount / total_investments if total_investments > 0 else 0
        
        # Analyze patterns
        patterns = {
            "investment_frequency": self._calculate_frequency(investments),
            "investment_size_distribution": self._analyze_size_distribution(investments),
            "sector_focus": self._analyze_sector_focus(investments),
            "geographic_distribution": self._analyze_geographic_distribution(investments),
            "temporal_pattern": self._analyze_temporal_pattern(investments)
        }
        
        # Risk assessment
        risk_level = self._assess_financial_risk(investments, total_amount)
        
        return {
            "profile_id": profile_id,
            "total_investments": total_investments,
            "total_amount": round(total_amount, 2),
            "average_amount": round(avg_amount, 2),
            "patterns": patterns,
            "risk_level": risk_level,
            "timestamp": datetime.now().isoformat()
        }
    
    def _calculate_frequency(self, investments: List[Dict]) -> str:
        """Calculate investment frequency"""
        if len(investments) < 2:
            return "SINGLE"
        
        # Calculate average days between investments
        dates = [datetime.fromisoformat(inv["investment_date"]) for inv in investments if inv.get("investment_date")]
        if len(dates) < 2:
            return "IRREGULAR"
        
        dates.sort()
        intervals = [(dates[i+1] - dates[i]).days for i in range(len(dates)-1)]
        avg_interval = sum(intervals) / len(intervals)
        
        if avg_interval < 30:
            return "VERY_FREQUENT"
        elif avg_interval < 90:
            return "FREQUENT"
        elif avg_interval < 180:
            return "MODERATE"
        else:
            return "INFREQUENT"
    
    def _analyze_size_distribution(self, investments: List[Dict]) -> Dict:
        """Analyze investment size distribution"""
        amounts = [float(inv.get("investment_amount", 0) or 0) for inv in investments]
        
        if not amounts:
            return {"distribution": "UNKNOWN"}
        
        total = sum(amounts)
        large_investments = sum(1 for amt in amounts if amt > total * 0.2)  # >20% of total
        
        return {
            "total_amount": round(total, 2),
            "average": round(sum(amounts) / len(amounts), 2),
            "max": round(max(amounts), 2),
            "min": round(min(amounts), 2),
            "large_investments_count": large_investments,
            "concentration": "HIGH" if large_investments > len(amounts) * 0.3 else "MODERATE"
        }
    
    def _analyze_sector_focus(self, investments: List[Dict]) -> Dict:
        """Analyze sector/industry focus"""
        sectors = defaultdict(int)
        
        for inv in investments:
            company_name = inv.get("company_name", "")
            # Would need to query company database for industry
            # For now, use placeholder
            sectors["Unknown"] += 1
        
        total = sum(sectors.values())
        focus_sectors = {sector: (count / total) * 100 for sector, count in sectors.items()}
        
        return {
            "sectors": dict(focus_sectors),
            "diversification": "HIGH" if len(sectors) > 5 else "MODERATE" if len(sectors) > 2 else "LOW"
        }
    
    def _analyze_geographic_distribution(self, investments: List[Dict]) -> Dict:
        """Analyze geographic distribution of investments"""
        countries = defaultdict(int)
        
        for inv in investments:
            # Would need company location data
            countries["Unknown"] += 1
        
        return {
            "countries": dict(countries),
            "geographic_diversity": "HIGH" if len(countries) > 3 else "LOW"
        }
    
    def _analyze_temporal_pattern(self, investments: List[Dict]) -> Dict:
        """Analyze temporal investment pattern"""
        if len(investments) < 2:
            return {"pattern": "INSUFFICIENT_DATA"}
        
        dates = [datetime.fromisoformat(inv["investment_date"]) for inv in investments if inv.get("investment_date")]
        dates.sort()
        
        # Check for clustering
        recent_investments = sum(1 for d in dates if (datetime.now() - d).days < 90)
        recent_ratio = recent_investments / len(dates) if dates else 0
        
        return {
            "total_period_days": (dates[-1] - dates[0]).days if len(dates) > 1 else 0,
            "recent_activity": "HIGH" if recent_ratio > 0.5 else "MODERATE" if recent_ratio > 0.2 else "LOW",
            "trend": "INCREASING" if recent_ratio > 0.4 else "STABLE" if recent_ratio > 0.2 else "DECREASING"
        }
    
    def _assess_financial_risk(self, investments: List[Dict], total_amount: float) -> str:
        """Assess financial risk level"""
        risk_score = 0
        
        # Large total amount
        if total_amount > 100000000:  # $100M+
            risk_score += 2
        elif total_amount > 10000000:  # $10M+
            risk_score += 1
        
        # Concentration risk
        if len(investments) < 3:
            risk_score += 2
        elif len(investments) < 10:
            risk_score += 1
        
        # Offshore indicators (would check company locations)
        # Placeholder
        
        if risk_score >= 4:
            return "HIGH"
        elif risk_score >= 2:
            return "MEDIUM"
        else:
            return "LOW"
    
    def map_financial_network(self, profile_id: str, depth: int = 2) -> Dict:
        """Map financial network around a profile"""
        network = {
            "central_node": profile_id,
            "direct_connections": [],
            "indirect_connections": [],
            "network_size": 0,
            "total_network_value": 0
        }
        
        # Get direct investments
        conn = sqlite3.connect(self.people_db)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        cursor.execute("""
            SELECT DISTINCT company_name
            FROM investment_portfolio
            WHERE profile_id = ?
        """, (profile_id,))
        
        companies = [row["company_name"] for row in cursor.fetchall()]
        
        # Find other investors in same companies
        if companies:
            placeholders = ','.join('?' * len(companies))
            cursor.execute(f"""
                SELECT DISTINCT profile_id, company_name
                FROM investment_portfolio
                WHERE company_name IN ({placeholders})
                AND profile_id != ?
            """, companies + [profile_id])
            
            connections = [dict(row) for row in cursor.fetchall()]
            network["direct_connections"] = connections
            network["network_size"] = len(set(c["profile_id"] for c in connections))
        
        conn.close()
        
        return network
    
    def detect_money_laundering_patterns(self, profile_id: str) -> Dict:
        """Detect potential money laundering patterns"""
        patterns = {
            "suspicious_indicators": [],
            "risk_score": 0,
            "risk_level": "LOW"
        }
        
        investment_analysis = self.analyze_investment_patterns(profile_id)
        
        # Check for suspicious patterns
        if investment_analysis["total_investments"] > 50:
            patterns["suspicious_indicators"].append("Very high number of investments")
            patterns["risk_score"] += 1
        
        if investment_analysis["patterns"]["investment_frequency"] == "VERY_FREQUENT":
            patterns["suspicious_indicators"].append("Unusually frequent investments")
            patterns["risk_score"] += 1
        
        if investment_analysis["patterns"]["size_distribution"]["concentration"] == "HIGH":
            patterns["suspicious_indicators"].append("High concentration in few investments")
            patterns["risk_score"] += 1
        
        # Determine risk level
        if patterns["risk_score"] >= 3:
            patterns["risk_level"] = "HIGH"
        elif patterns["risk_score"] >= 2:
            patterns["risk_level"] = "MEDIUM"
        
        return patterns
    
    def generate_financial_intelligence_report(self, profile_id: str) -> str:
        """Generate comprehensive financial intelligence report"""
        investment_analysis = self.analyze_investment_patterns(profile_id)
        network = self.map_financial_network(profile_id)
        ml_patterns = self.detect_money_laundering_patterns(profile_id)
        
        report = f"""
================================================================================
FINANCIAL INTELLIGENCE REPORT
Profile ID: {profile_id}
Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
================================================================================

INVESTMENT ANALYSIS:
--------------------
Total Investments: {investment_analysis['total_investments']:,}
Total Amount: ${investment_analysis['total_amount']:,.2f}
Average Amount: ${investment_analysis['average_amount']:,.2f}
Risk Level: {investment_analysis['risk_level']}

INVESTMENT PATTERNS:
--------------------
Frequency: {investment_analysis['patterns']['investment_frequency']}
Diversification: {investment_analysis['patterns']['sector_focus']['diversification']}
Geographic Diversity: {investment_analysis['patterns']['geographic_distribution']['geographic_diversity']}
Temporal Trend: {investment_analysis['patterns']['temporal_pattern']['trend']}

FINANCIAL NETWORK:
-----------------
Network Size: {network['network_size']:,} connections
Direct Connections: {len(network['direct_connections']):,}

MONEY LAUNDERING ASSESSMENT:
----------------------------
Risk Level: {ml_patterns['risk_level']}
Risk Score: {ml_patterns['risk_score']}/3
Suspicious Indicators: {len(ml_patterns['suspicious_indicators'])}
"""
        if ml_patterns['suspicious_indicators']:
            report += "\nIndicators:\n"
            for indicator in ml_patterns['suspicious_indicators']:
                report += f"  • {indicator}\n"
        
        return report


if __name__ == "__main__":
    # Test financial intelligence
    print("=" * 80)
    print("FINANCIAL INTELLIGENCE (FININT) SYSTEM")
    print("=" * 80)
    
    fin_intel = FinancialIntelligence()
    
    # Test with sample profile
    sample_profile_id = "test_profile_1"
    
    analysis = fin_intel.analyze_investment_patterns(sample_profile_id)
    print(f"\n✅ Investment Analysis:")
    print(f"  Total Investments: {analysis['total_investments']}")
    print(f"  Total Amount: ${analysis['total_amount']:,.2f}")
    print(f"  Risk Level: {analysis['risk_level']}")
    
    network = fin_intel.map_financial_network(sample_profile_id)
    print(f"\n✅ Financial Network:")
    print(f"  Network Size: {network['network_size']:,} connections")
    
    ml_patterns = fin_intel.detect_money_laundering_patterns(sample_profile_id)
    print(f"\n✅ Money Laundering Assessment:")
    print(f"  Risk Level: {ml_patterns['risk_level']}")
    
    print("\n✅ Financial intelligence system ready!")




