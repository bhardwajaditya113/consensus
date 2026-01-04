"""
Threat Intelligence & Pattern Detection Module
World-Class Intelligence Consensus System
"""

import sqlite3
from typing import List, Dict, Optional, Tuple
from datetime import datetime, timedelta
import json
import re
from collections import defaultdict

try:
    import numpy as np
    from sklearn.ensemble import IsolationForest
    from sklearn.preprocessing import StandardScaler
    import joblib
    ML_AVAILABLE = True
except ImportError:
    ML_AVAILABLE = False
    print("⚠️  ML libraries not installed. Using rule-based detection. Install: pip install scikit-learn numpy joblib")


class ThreatIntelligence:
    """
    Threat Intelligence & Pattern Detection System
    Detects anomalies, patterns, and potential threats
    """
    
    def __init__(self, people_db_path: str = "global_people.db",
                 companies_db_path: str = "global_companies.db"):
        self.people_db = people_db_path
        self.companies_db = companies_db_path
        self.ml_available = ML_AVAILABLE
        
        # Threat patterns and indicators
        self.threat_patterns = {
            "suspicious_activity": [
                "rapid_profile_changes",
                "multiple_identities",
                "unusual_connections",
                "high_risk_countries",
                "sanctioned_entities"
            ],
            "financial_risk": [
                "large_transactions",
                "offshore_accounts",
                "suspicious_investments",
                "money_laundering_patterns"
            ],
            "cyber_threat": [
                "dark_web_mentions",
                "data_breach_involvement",
                "malware_connections",
                "phishing_campaigns"
            ],
            "terrorism": [
                "watchlist_matches",
                "radicalization_indicators",
                "suspicious_networks",
                "high_risk_associations"
            ]
        }
        
        # Risk scoring weights
        self.risk_weights = {
            "suspicious_activity": 0.3,
            "financial_risk": 0.25,
            "cyber_threat": 0.25,
            "terrorism": 0.2
        }
        
        # ML models (if available)
        if self.ml_available:
            self.anomaly_detector = IsolationForest(contamination=0.1, random_state=42)
            self.scaler = StandardScaler()
            self.models_trained = False
    
    def calculate_risk_score(self, profile_data: Dict) -> Dict:
        """Calculate comprehensive risk score for a profile"""
        risk_factors = {}
        total_score = 0.0
        
        # Check suspicious activity patterns
        suspicious_score = self._check_suspicious_activity(profile_data)
        risk_factors["suspicious_activity"] = suspicious_score
        total_score += suspicious_score * self.risk_weights["suspicious_activity"]
        
        # Check financial risk
        financial_score = self._check_financial_risk(profile_data)
        risk_factors["financial_risk"] = financial_score
        total_score += financial_score * self.risk_weights["financial_risk"]
        
        # Check cyber threat indicators
        cyber_score = self._check_cyber_threat(profile_data)
        risk_factors["cyber_threat"] = cyber_score
        total_score += cyber_score * self.risk_weights["cyber_threat"]
        
        # Check terrorism indicators
        terrorism_score = self._check_terrorism_indicators(profile_data)
        risk_factors["terrorism"] = terrorism_score
        total_score += terrorism_score * self.risk_weights["terrorism"]
        
        # Normalize to 0-100 scale
        risk_score = min(100, max(0, total_score * 100))
        
        # Determine risk level
        if risk_score >= 70:
            risk_level = "CRITICAL"
        elif risk_score >= 50:
            risk_level = "HIGH"
        elif risk_score >= 30:
            risk_level = "MEDIUM"
        elif risk_score >= 10:
            risk_level = "LOW"
        else:
            risk_level = "MINIMAL"
        
        return {
            "risk_score": round(risk_score, 2),
            "risk_level": risk_level,
            "risk_factors": risk_factors,
            "timestamp": datetime.now().isoformat()
        }
    
    def _check_suspicious_activity(self, profile_data: Dict) -> float:
        """Check for suspicious activity patterns"""
        score = 0.0
        
        # Multiple email addresses (potential identity fraud)
        email_count = len([k for k in profile_data.keys() if 'email' in k.lower() and profile_data.get(k)])
        if email_count > 3:
            score += 0.3
        
        # Rapid profile changes (check last_updated vs created_at)
        if profile_data.get("last_updated") and profile_data.get("created_at"):
            try:
                created = datetime.fromisoformat(profile_data["created_at"].replace('Z', '+00:00'))
                updated = datetime.fromisoformat(profile_data["last_updated"].replace('Z', '+00:00'))
                days_diff = (updated - created).days
                if days_diff < 1 and profile_data.get("profile_completeness", 0) > 80:
                    score += 0.2  # Very complete profile created very recently
            except:
                pass
        
        # High-risk countries (sanctioned or conflict zones)
        high_risk_countries = ["IR", "KP", "SY", "CU", "VE", "RU"]  # Example list
        country_code = self._get_country_code(profile_data.get("country", ""))
        if country_code in high_risk_countries:
            score += 0.3
        
        # Unusual connections (would need link analysis)
        # This is a placeholder - would integrate with LinkAnalysis
        if profile_data.get("is_investor") and profile_data.get("investment_focus"):
            focus = profile_data["investment_focus"].lower()
            suspicious_focus = ["crypto", "offshore", "shell"]
            if any(sf in focus for sf in suspicious_focus):
                score += 0.2
        
        return min(1.0, score)
    
    def _check_financial_risk(self, profile_data: Dict) -> float:
        """Check for financial risk indicators"""
        score = 0.0
        
        # Large investment amounts
        if profile_data.get("net_worth"):
            try:
                net_worth = float(str(profile_data["net_worth"]).replace(',', '').replace('$', ''))
                if net_worth > 100000000:  # $100M+
                    score += 0.2
                if net_worth > 1000000000:  # $1B+
                    score += 0.3
            except:
                pass
        
        # Offshore indicators
        country = profile_data.get("country", "").lower()
        offshore_jurisdictions = ["cayman", "british virgin", "bermuda", "panama", "switzerland"]
        if any(oj in country for oj in offshore_jurisdictions):
            score += 0.3
        
        # Suspicious investment patterns
        if profile_data.get("is_investor"):
            investor_type = profile_data.get("investor_type", "").lower()
            if "shell" in investor_type or "offshore" in investor_type:
                score += 0.4
        
        return min(1.0, score)
    
    def _check_cyber_threat(self, profile_data: Dict) -> float:
        """Check for cyber threat indicators"""
        score = 0.0
        
        # Dark web mentions (would need dark web monitoring)
        # Placeholder for integration
        
        # Suspicious email patterns
        email = profile_data.get("email", "")
        if email:
            suspicious_patterns = [
                r"temp\d+@",  # Temporary emails
                r"\.onion$",  # Tor addresses
                r"10minutemail",  # Disposable emails
            ]
            for pattern in suspicious_patterns:
                if re.search(pattern, email, re.IGNORECASE):
                    score += 0.3
        
        # GitHub activity (if available)
        github_url = profile_data.get("github_url", "")
        if github_url:
            # Would check for malicious repositories, etc.
            pass
        
        return min(1.0, score)
    
    def _check_terrorism_indicators(self, profile_data: Dict) -> float:
        """Check for terrorism-related indicators"""
        score = 0.0
        
        # Watchlist matching (would integrate with watchlists)
        # Placeholder
        
        # High-risk country associations
        country_code = self._get_country_code(profile_data.get("country", ""))
        terrorism_risk_countries = ["AF", "IQ", "SY", "YE", "SO"]  # Example
        if country_code in terrorism_risk_countries:
            score += 0.2
        
        # Suspicious network connections (would need link analysis)
        # Placeholder
        
        return min(1.0, score)
    
    def _get_country_code(self, country_name: str) -> str:
        """Convert country name to ISO code (simplified)"""
        country_map = {
            "united states": "US", "usa": "US",
            "iran": "IR", "north korea": "KP", "syria": "SY",
            "cuba": "CU", "venezuela": "VE", "russia": "RU",
            "afghanistan": "AF", "iraq": "IQ", "yemen": "YE", "somalia": "SO"
        }
        return country_map.get(country_name.lower(), "")
    
    def detect_anomalies(self, profiles: List[Dict], use_ml: bool = True) -> List[Dict]:
        """Detect anomalous profiles using ML or rule-based methods"""
        anomalies = []
        
        if use_ml and self.ml_available and len(profiles) > 10:
            # Extract features
            features = []
            feature_profiles = []
            
            for profile in profiles:
                feature_vector = self._extract_features(profile)
                if feature_vector:
                    features.append(feature_vector)
                    feature_profiles.append(profile)
            
            if len(features) > 10:
                # Train or use existing model
                if not self.models_trained:
                    X = np.array(features)
                    X_scaled = self.scaler.fit_transform(X)
                    self.anomaly_detector.fit(X_scaled)
                    self.models_trained = True
                
                # Predict anomalies
                X = np.array(features)
                X_scaled = self.scaler.transform(X)
                predictions = self.anomaly_detector.predict(X_scaled)
                
                # -1 indicates anomaly
                for i, (pred, profile) in enumerate(zip(predictions, feature_profiles)):
                    if pred == -1:
                        risk_assessment = self.calculate_risk_score(profile)
                        anomalies.append({
                            "profile": profile,
                            "anomaly_score": float(self.anomaly_detector.score_samples([X_scaled[i]])[0]),
                            "risk_assessment": risk_assessment,
                            "detection_method": "ML"
                        })
        else:
            # Rule-based anomaly detection
            for profile in profiles:
                risk_assessment = self.calculate_risk_score(profile)
                if risk_assessment["risk_score"] >= 50:  # High or critical risk
                    anomalies.append({
                        "profile": profile,
                        "anomaly_score": risk_assessment["risk_score"] / 100,
                        "risk_assessment": risk_assessment,
                        "detection_method": "Rule-based"
                    })
        
        # Sort by anomaly score
        anomalies.sort(key=lambda x: x["anomaly_score"], reverse=True)
        
        return anomalies
    
    def _extract_features(self, profile: Dict) -> Optional[List[float]]:
        """Extract numerical features from profile for ML"""
        try:
            features = []
            
            # Profile completeness
            features.append(float(profile.get("profile_completeness", 0) or 0))
            
            # Is investor
            features.append(1.0 if profile.get("is_investor") else 0.0)
            
            # Is founder/CEO/CFO
            features.append(1.0 if profile.get("is_founder") else 0.0)
            features.append(1.0 if profile.get("is_ceo") else 0.0)
            features.append(1.0 if profile.get("is_cfo") else 0.0)
            
            # Has email
            features.append(1.0 if profile.get("email") else 0.0)
            
            # Has LinkedIn
            features.append(1.0 if profile.get("linkedin_url") else 0.0)
            
            # Net worth (normalized)
            net_worth = 0.0
            if profile.get("net_worth"):
                try:
                    net_worth = float(str(profile["net_worth"]).replace(',', '').replace('$', ''))
                    net_worth = min(1.0, net_worth / 1000000000)  # Normalize to 0-1 (max $1B)
                except:
                    pass
            features.append(net_worth)
            
            return features if len(features) > 0 else None
        except Exception as e:
            print(f"Error extracting features: {e}")
            return None
    
    def scan_database_for_threats(self, limit: int = 1000) -> Dict:
        """Scan entire database for potential threats"""
        print("🔍 Scanning database for threats...")
        
        conn = sqlite3.connect(self.people_db)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        cursor.execute(f"SELECT * FROM profiles LIMIT {limit}")
        profiles = [dict(row) for row in cursor.fetchall()]
        
        conn.close()
        
        # Detect anomalies
        anomalies = self.detect_anomalies(profiles)
        
        # Categorize threats
        threat_summary = {
            "total_scanned": len(profiles),
            "anomalies_detected": len(anomalies),
            "critical_threats": len([a for a in anomalies if a["risk_assessment"]["risk_level"] == "CRITICAL"]),
            "high_threats": len([a for a in anomalies if a["risk_assessment"]["risk_level"] == "HIGH"]),
            "medium_threats": len([a for a in anomalies if a["risk_assessment"]["risk_level"] == "MEDIUM"]),
            "threats_by_category": defaultdict(int),
            "top_threats": anomalies[:10]
        }
        
        for anomaly in anomalies:
            risk_level = anomaly["risk_assessment"]["risk_level"]
            threat_summary["threats_by_category"][risk_level] += 1
        
        return threat_summary
    
    def generate_threat_report(self, threat_summary: Dict) -> str:
        """Generate human-readable threat report"""
        report = f"""
================================================================================
THREAT INTELLIGENCE REPORT
Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
================================================================================

SCAN SUMMARY:
------------
Total Profiles Scanned: {threat_summary['total_scanned']:,}
Anomalies Detected: {threat_summary['anomalies_detected']:,}
Critical Threats: {threat_summary['critical_threats']:,}
High Threats: {threat_summary['high_threats']:,}
Medium Threats: {threat_summary['medium_threats']:,}

THREAT BREAKDOWN:
----------------
"""
        for level, count in threat_summary["threats_by_category"].items():
            report += f"  {level}: {count:,}\n"
        
        report += "\nTOP THREATS:\n------------\n"
        for i, threat in enumerate(threat_summary["top_threats"][:5], 1):
            profile = threat["profile"]
            risk = threat["risk_assessment"]
            report += f"""
{i}. {profile.get('full_name', 'Unknown')}
   Risk Score: {risk['risk_score']}/100 ({risk['risk_level']})
   Country: {profile.get('country', 'Unknown')}
   Company: {profile.get('company', 'Unknown')}
   Detection Method: {threat['detection_method']}
"""
        
        return report


if __name__ == "__main__":
    # Test the threat intelligence system
    print("=" * 80)
    print("THREAT INTELLIGENCE & PATTERN DETECTION SYSTEM")
    print("=" * 80)
    
    threat_intel = ThreatIntelligence()
    
    # Scan database
    threat_summary = threat_intel.scan_database_for_threats(limit=100)
    
    print(f"\n✅ Threat scan complete:")
    print(f"  • Scanned: {threat_summary['total_scanned']:,} profiles")
    print(f"  • Anomalies: {threat_summary['anomalies_detected']:,}")
    print(f"  • Critical: {threat_summary['critical_threats']:,}")
    print(f"  • High: {threat_summary['high_threats']:,}")
    
    # Generate report
    report = threat_intel.generate_threat_report(threat_summary)
    print(report)
    
    print("\n✅ Threat intelligence system ready!")




