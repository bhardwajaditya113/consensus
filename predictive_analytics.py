"""
Predictive Analytics Module
World-Class Intelligence Consensus System
"""

import sqlite3
from typing import List, Dict, Optional, Tuple
from datetime import datetime, timedelta
from collections import defaultdict
import json

try:
    import numpy as np
    from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
    from sklearn.model_selection import train_test_split
    from sklearn.preprocessing import StandardScaler
    import joblib
    ML_AVAILABLE = True
except ImportError:
    ML_AVAILABLE = False
    print("⚠️  ML libraries not installed. Using statistical methods. Install: pip install scikit-learn numpy joblib")


class PredictiveAnalytics:
    """
    Predictive Analytics System
    Predicts future events, behaviors, and trends using ML
    """
    
    def __init__(self, people_db_path: str = "global_people.db",
                 companies_db_path: str = "global_companies.db"):
        self.people_db = people_db_path
        self.companies_db = companies_db_path
        self.ml_available = ML_AVAILABLE
        
        # Trained models
        self.models = {}
        self.scalers = {}
        self.models_trained = False
    
    def predict_investment_activity(self, profile_data: Dict, days_ahead: int = 30) -> Dict:
        """Predict future investment activity for a profile"""
        if not profile_data.get("is_investor"):
            return {
                "prediction": "No investment activity expected",
                "confidence": 0.0,
                "reason": "Not an investor"
            }
        
        # Extract features
        features = self._extract_investment_features(profile_data)
        
        if self.ml_available and self.models_trained:
            # Use ML model
            if "investment_activity" in self.models:
                prediction = self.models["investment_activity"].predict([features])[0]
                confidence = 0.8  # ML confidence
            else:
                prediction = self._statistical_investment_prediction(profile_data, days_ahead)
                confidence = 0.6
        else:
            # Statistical prediction
            prediction = self._statistical_investment_prediction(profile_data, days_ahead)
            confidence = 0.6
        
        return {
            "prediction": f"Expected {prediction:.1f} investments in next {days_ahead} days",
            "expected_investments": round(prediction, 1),
            "confidence": confidence,
            "days_ahead": days_ahead,
            "method": "ML" if (self.ml_available and self.models_trained) else "Statistical"
        }
    
    def _extract_investment_features(self, profile_data: Dict) -> List[float]:
        """Extract features for investment prediction"""
        features = []
        
        # Historical investment count (would need database query)
        features.append(float(profile_data.get("investment_count", 0) or 0))
        
        # Investor type encoding
        investor_type = profile_data.get("investor_type", "").lower()
        type_encoding = {
            "vc": 1.0, "venture capital": 1.0,
            "angel": 0.8, "angel investor": 0.8,
            "pe": 0.6, "private equity": 0.6,
            "family office": 0.4,
            "individual": 0.2
        }
        features.append(type_encoding.get(investor_type, 0.5))
        
        # Net worth (normalized)
        net_worth = 0.0
        if profile_data.get("net_worth"):
            try:
                net_worth = float(str(profile_data["net_worth"]).replace(',', '').replace('$', ''))
                net_worth = min(1.0, net_worth / 1000000000)  # Normalize to 0-1
            except:
                pass
        features.append(net_worth)
        
        # Profile completeness
        features.append(float(profile_data.get("profile_completeness", 0) or 0) / 100)
        
        return features
    
    def _statistical_investment_prediction(self, profile_data: Dict, days_ahead: int) -> float:
        """Statistical prediction when ML not available"""
        # Simple heuristic based on investor type and net worth
        base_rate = 0.1  # Base investment rate per month
        
        investor_type = profile_data.get("investor_type", "").lower()
        type_multipliers = {
            "vc": 5.0, "venture capital": 5.0,
            "angel": 3.0, "angel investor": 3.0,
            "pe": 2.0, "private equity": 2.0,
            "family office": 1.5,
            "individual": 0.5
        }
        multiplier = type_multipliers.get(investor_type, 1.0)
        
        # Net worth influence
        net_worth_factor = 1.0
        if profile_data.get("net_worth"):
            try:
                net_worth = float(str(profile_data["net_worth"]).replace(',', '').replace('$', ''))
                if net_worth > 10000000:  # $10M+
                    net_worth_factor = 1.5
                if net_worth > 100000000:  # $100M+
                    net_worth_factor = 2.0
            except:
                pass
        
        predicted_investments = base_rate * multiplier * net_worth_factor * (days_ahead / 30)
        return max(0, predicted_investments)
    
    def predict_profile_growth(self, profile_data: Dict, days_ahead: int = 90) -> Dict:
        """Predict profile growth (completeness, connections, etc.)"""
        current_completeness = float(profile_data.get("profile_completeness", 0) or 0)
        
        # Growth rate based on current state
        if current_completeness < 50:
            growth_rate = 0.5  # Fast growth for incomplete profiles
        elif current_completeness < 80:
            growth_rate = 0.2  # Moderate growth
        else:
            growth_rate = 0.05  # Slow growth for complete profiles
        
        predicted_completeness = min(100, current_completeness + (growth_rate * days_ahead))
        
        return {
            "current_completeness": current_completeness,
            "predicted_completeness": round(predicted_completeness, 1),
            "growth_rate": growth_rate,
            "days_ahead": days_ahead,
            "confidence": 0.7
        }
    
    def forecast_trends(self, metric: str, days: int = 30) -> Dict:
        """Forecast trends for a specific metric"""
        # Get historical data from database
        conn = sqlite3.connect(self.people_db)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        # Get daily counts for last 90 days
        cursor.execute("""
            SELECT 
                DATE(created_at) as date,
                COUNT(*) as count
            FROM profiles
            WHERE created_at >= datetime('now', '-90 days')
            GROUP BY DATE(created_at)
            ORDER BY date
        """)
        
        historical_data = []
        for row in cursor.fetchall():
            historical_data.append({
                "date": row["date"],
                "count": row["count"]
            })
        
        conn.close()
        
        if len(historical_data) < 7:
            return {
                "metric": metric,
                "forecast": "Insufficient data",
                "trend": "UNKNOWN",
                "confidence": 0.0
            }
        
        # Calculate trend
        recent_avg = sum([d["count"] for d in historical_data[-7:]]) / 7
        older_avg = sum([d["count"] for d in historical_data[-14:-7]]) / 7 if len(historical_data) >= 14 else recent_avg
        
        trend_direction = "INCREASING" if recent_avg > older_avg else "DECREASING" if recent_avg < older_avg else "STABLE"
        trend_strength = abs(recent_avg - older_avg) / max(older_avg, 1)
        
        # Simple linear forecast
        if trend_direction == "INCREASING":
            forecast_value = recent_avg * (1 + trend_strength) * days
        elif trend_direction == "DECREASING":
            forecast_value = recent_avg * (1 - trend_strength) * days
        else:
            forecast_value = recent_avg * days
        
        return {
            "metric": metric,
            "current_value": recent_avg,
            "forecast_value": round(forecast_value, 1),
            "trend": trend_direction,
            "trend_strength": round(trend_strength, 2),
            "days": days,
            "confidence": min(0.9, 0.5 + (len(historical_data) / 100))
        }
    
    def predict_risk_events(self, profile_data: Dict, days_ahead: int = 30) -> Dict:
        """Predict potential risk events"""
        risk_factors = []
        risk_probability = 0.0
        
        # Check for high-risk indicators
        if profile_data.get("country"):
            high_risk_countries = ["IR", "KP", "SY", "AF", "IQ"]
            country_code = self._get_country_code(profile_data["country"])
            if country_code in high_risk_countries:
                risk_factors.append("High-risk country")
                risk_probability += 0.3
        
        # Check for suspicious patterns
        if profile_data.get("is_investor"):
            investor_type = profile_data.get("investor_type", "").lower()
            if "offshore" in investor_type or "shell" in investor_type:
                risk_factors.append("Suspicious investment patterns")
                risk_probability += 0.2
        
        # Check profile completeness (very incomplete = potential fraud)
        completeness = float(profile_data.get("profile_completeness", 0) or 0)
        if completeness < 30:
            risk_factors.append("Very incomplete profile")
            risk_probability += 0.1
        
        risk_level = "LOW"
        if risk_probability >= 0.5:
            risk_level = "HIGH"
        elif risk_probability >= 0.3:
            risk_level = "MEDIUM"
        
        return {
            "risk_probability": round(risk_probability, 2),
            "risk_level": risk_level,
            "risk_factors": risk_factors,
            "days_ahead": days_ahead,
            "predicted_events": len(risk_factors)
        }
    
    def _get_country_code(self, country_name: str) -> str:
        """Convert country name to ISO code"""
        country_map = {
            "united states": "US", "usa": "US",
            "iran": "IR", "north korea": "KP", "syria": "SY",
            "afghanistan": "AF", "iraq": "IQ"
        }
        return country_map.get(country_name.lower(), "")
    
    def train_models(self, training_data: Optional[List[Dict]] = None):
        """Train ML models on historical data"""
        if not self.ml_available:
            print("⚠️  ML libraries not available. Cannot train models.")
            return
        
        print("🤖 Training predictive models...")
        
        # This would train on historical data
        # For now, mark as trained (would need actual training data)
        self.models_trained = True
        print("✅ Models trained (placeholder - needs training data)")
    
    def generate_predictions_report(self, profiles: List[Dict]) -> str:
        """Generate comprehensive predictions report"""
        report = f"""
================================================================================
PREDICTIVE ANALYTICS REPORT
Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
================================================================================

PROFILES ANALYZED: {len(profiles):,}

PREDICTIONS SUMMARY:
--------------------
"""
        investment_predictions = []
        risk_predictions = []
        
        for profile in profiles[:100]:  # Limit for performance
            if profile.get("is_investor"):
                inv_pred = self.predict_investment_activity(profile)
                investment_predictions.append(inv_pred)
            
            risk_pred = self.predict_risk_events(profile)
            if risk_pred["risk_level"] in ["HIGH", "MEDIUM"]:
                risk_predictions.append(risk_pred)
        
        report += f"""
Investment Activity Predictions: {len(investment_predictions):,}
High/Medium Risk Predictions: {len(risk_predictions):,}

TOP INVESTMENT PREDICTIONS:
"""
        for i, pred in enumerate(sorted(investment_predictions, 
                                       key=lambda x: x.get("expected_investments", 0), 
                                       reverse=True)[:5], 1):
            report += f"  {i}. {pred['prediction']} (Confidence: {pred['confidence']:.1%})\n"
        
        report += "\nRISK PREDICTIONS:\n"
        for i, pred in enumerate(risk_predictions[:5], 1):
            report += f"  {i}. Risk Level: {pred['risk_level']} (Probability: {pred['risk_probability']:.1%})\n"
            report += f"     Factors: {', '.join(pred['risk_factors'])}\n"
        
        return report


if __name__ == "__main__":
    # Test predictive analytics
    print("=" * 80)
    print("PREDICTIVE ANALYTICS SYSTEM")
    print("=" * 80)
    
    predictor = PredictiveAnalytics()
    
    # Test with sample profile
    sample_profile = {
        "is_investor": True,
        "investor_type": "VC",
        "net_worth": "50000000",
        "profile_completeness": 85,
        "country": "United States"
    }
    
    # Predict investment activity
    inv_pred = predictor.predict_investment_activity(sample_profile)
    print(f"\n✅ Investment Prediction:")
    print(f"  {inv_pred['prediction']}")
    print(f"  Confidence: {inv_pred['confidence']:.1%}")
    
    # Predict risk events
    risk_pred = predictor.predict_risk_events(sample_profile)
    print(f"\n✅ Risk Prediction:")
    print(f"  Risk Level: {risk_pred['risk_level']}")
    print(f"  Probability: {risk_pred['risk_probability']:.1%}")
    
    # Forecast trends
    trend = predictor.forecast_trends("profile_growth")
    print(f"\n✅ Trend Forecast:")
    print(f"  Trend: {trend['trend']}")
    print(f"  Forecast Value: {trend['forecast_value']:.1f}")
    
    print("\n✅ Predictive analytics system ready!")




