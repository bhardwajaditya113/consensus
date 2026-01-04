"""
Sentiment & Behavioral Analysis Module
World-Class Intelligence Consensus System
"""

import sqlite3
from typing import List, Dict, Optional
from datetime import datetime
from collections import defaultdict
import re

try:
    from transformers import pipeline
    import torch
    TRANSFORMERS_AVAILABLE = True
except ImportError:
    TRANSFORMERS_AVAILABLE = False
    print("⚠️  Transformers not installed. Using rule-based sentiment. Install: pip install transformers torch")

try:
    import spacy
    SPACY_AVAILABLE = True
except ImportError:
    SPACY_AVAILABLE = False
    print("⚠️  spaCy not installed. Basic NLP only. Install: pip install spacy && python -m spacy download en_core_web_sm")


class SentimentAnalysis:
    """
    Sentiment & Behavioral Analysis System
    Analyzes text sentiment, behavioral patterns, and communication styles
    """
    
    def __init__(self):
        self.transformers_available = TRANSFORMERS_AVAILABLE
        self.spacy_available = SPACY_AVAILABLE
        
        if self.transformers_available:
            try:
                self.sentiment_pipeline = pipeline("sentiment-analysis", 
                                                  model="distilbert-base-uncased-finetuned-sst-2-english")
            except:
                self.sentiment_pipeline = None
                self.transformers_available = False
        
        if self.spacy_available:
            try:
                self.nlp = spacy.load("en_core_web_sm")
            except:
                self.nlp = None
                self.spacy_available = False
        
        # Sentiment keywords
        self.positive_keywords = [
            "success", "growth", "profit", "excellent", "great", "amazing",
            "outstanding", "achievement", "win", "victory", "positive"
        ]
        self.negative_keywords = [
            "failure", "loss", "decline", "poor", "bad", "terrible",
            "crisis", "problem", "issue", "concern", "negative", "risk"
        ]
    
    def analyze_sentiment(self, text: str) -> Dict:
        """Analyze sentiment of text"""
        if not text:
            return {
                "sentiment": "NEUTRAL",
                "score": 0.0,
                "confidence": 0.0
            }
        
        if self.transformers_available and self.sentiment_pipeline:
            try:
                result = self.sentiment_pipeline(text[:512])  # Limit length
                label = result[0]["label"]
                score = result[0]["score"]
                
                sentiment = "POSITIVE" if label == "POSITIVE" else "NEGATIVE"
                if score < 0.6:
                    sentiment = "NEUTRAL"
                    score = 0.5
                
                return {
                    "sentiment": sentiment,
                    "score": score,
                    "confidence": score,
                    "method": "ML"
                }
            except Exception as e:
                print(f"ML sentiment analysis error: {e}")
        
        # Rule-based fallback
        return self._rule_based_sentiment(text)
    
    def _rule_based_sentiment(self, text: str) -> Dict:
        """Rule-based sentiment analysis"""
        text_lower = text.lower()
        
        positive_count = sum(1 for keyword in self.positive_keywords if keyword in text_lower)
        negative_count = sum(1 for keyword in self.negative_keywords if keyword in text_lower)
        
        total = positive_count + negative_count
        if total == 0:
            return {
                "sentiment": "NEUTRAL",
                "score": 0.5,
                "confidence": 0.3,
                "method": "Rule-based"
            }
        
        score = positive_count / total
        if score > 0.6:
            sentiment = "POSITIVE"
        elif score < 0.4:
            sentiment = "NEGATIVE"
        else:
            sentiment = "NEUTRAL"
        
        return {
            "sentiment": sentiment,
            "score": score,
            "confidence": min(0.8, total / 10),
            "method": "Rule-based"
        }
    
    def analyze_behavioral_patterns(self, profile_data: Dict, activity_history: Optional[List[Dict]] = None) -> Dict:
        """Analyze behavioral patterns from profile and activity"""
        patterns = {
            "activity_level": "UNKNOWN",
            "communication_style": "UNKNOWN",
            "network_behavior": "UNKNOWN",
            "risk_behavior": "UNKNOWN"
        }
        
        # Activity level
        completeness = float(profile_data.get("profile_completeness", 0) or 0)
        if completeness > 80:
            patterns["activity_level"] = "HIGH"
        elif completeness > 50:
            patterns["activity_level"] = "MEDIUM"
        else:
            patterns["activity_level"] = "LOW"
        
        # Communication style (based on available channels)
        channels = []
        if profile_data.get("email"):
            channels.append("email")
        if profile_data.get("linkedin_url"):
            channels.append("linkedin")
        if profile_data.get("twitter_url"):
            channels.append("twitter")
        if profile_data.get("github_url"):
            channels.append("github")
        
        if len(channels) >= 4:
            patterns["communication_style"] = "MULTI_CHANNEL"
        elif len(channels) >= 2:
            patterns["communication_style"] = "MODERATE"
        else:
            patterns["communication_style"] = "LIMITED"
        
        # Network behavior
        if profile_data.get("is_investor") or profile_data.get("is_founder"):
            patterns["network_behavior"] = "INFLUENCER"
        elif profile_data.get("is_ceo") or profile_data.get("is_cfo"):
            patterns["network_behavior"] = "LEADER"
        else:
            patterns["network_behavior"] = "STANDARD"
        
        # Risk behavior
        risk_indicators = 0
        if profile_data.get("country"):
            high_risk_countries = ["IR", "KP", "SY"]
            country_code = self._get_country_code(profile_data["country"])
            if country_code in high_risk_countries:
                risk_indicators += 1
        
        if profile_data.get("investor_type"):
            if "offshore" in profile_data["investor_type"].lower():
                risk_indicators += 1
        
        if risk_indicators >= 2:
            patterns["risk_behavior"] = "HIGH"
        elif risk_indicators >= 1:
            patterns["risk_behavior"] = "MEDIUM"
        else:
            patterns["risk_behavior"] = "LOW"
        
        return patterns
    
    def calculate_influence_score(self, profile_data: Dict, connections: Optional[int] = None) -> Dict:
        """Calculate influence score for a profile"""
        score = 0.0
        factors = []
        
        # Role-based influence
        if profile_data.get("is_ceo"):
            score += 30
            factors.append("CEO role")
        if profile_data.get("is_founder"):
            score += 25
            factors.append("Founder role")
        if profile_data.get("is_cfo"):
            score += 20
            factors.append("CFO role")
        if profile_data.get("is_investor"):
            score += 15
            factors.append("Investor role")
        
        # Network size (if available)
        if connections:
            if connections > 1000:
                score += 20
                factors.append("Large network")
            elif connections > 100:
                score += 10
                factors.append("Moderate network")
        
        # Social media presence
        social_channels = 0
        if profile_data.get("linkedin_url"):
            social_channels += 1
        if profile_data.get("twitter_url"):
            social_channels += 1
        if profile_data.get("github_url"):
            social_channels += 1
        
        if social_channels >= 3:
            score += 10
            factors.append("Strong social presence")
        elif social_channels >= 2:
            score += 5
            factors.append("Moderate social presence")
        
        # Company size (if available)
        # Would need to query company database
        
        # Normalize to 0-100
        influence_score = min(100, score)
        
        return {
            "influence_score": round(influence_score, 1),
            "factors": factors,
            "level": self._get_influence_level(influence_score)
        }
    
    def _get_influence_level(self, score: float) -> str:
        """Get influence level from score"""
        if score >= 70:
            return "VERY_HIGH"
        elif score >= 50:
            return "HIGH"
        elif score >= 30:
            return "MEDIUM"
        elif score >= 15:
            return "LOW"
        else:
            return "MINIMAL"
    
    def _get_country_code(self, country_name: str) -> str:
        """Convert country name to ISO code"""
        country_map = {
            "united states": "US", "usa": "US",
            "iran": "IR", "north korea": "KP", "syria": "SY"
        }
        return country_map.get(country_name.lower(), "")
    
    def analyze_communication_network(self, profile_data: Dict) -> Dict:
        """Analyze communication network from profile"""
        network = {
            "channels": [],
            "primary_channel": None,
            "network_size": "UNKNOWN",
            "engagement_level": "UNKNOWN"
        }
        
        # Identify communication channels
        if profile_data.get("email"):
            network["channels"].append("email")
        if profile_data.get("linkedin_url"):
            network["channels"].append("linkedin")
        if profile_data.get("twitter_url"):
            network["channels"].append("twitter")
        if profile_data.get("github_url"):
            network["channels"].append("github")
        if profile_data.get("facebook_url"):
            network["channels"].append("facebook")
        
        # Determine primary channel
        if network["channels"]:
            # Prioritize professional channels
            if "linkedin" in network["channels"]:
                network["primary_channel"] = "linkedin"
            elif "email" in network["channels"]:
                network["primary_channel"] = "email"
            else:
                network["primary_channel"] = network["channels"][0]
        
        # Estimate network size
        channel_count = len(network["channels"])
        if channel_count >= 4:
            network["network_size"] = "LARGE"
            network["engagement_level"] = "HIGH"
        elif channel_count >= 2:
            network["network_size"] = "MEDIUM"
            network["engagement_level"] = "MODERATE"
        else:
            network["network_size"] = "SMALL"
            network["engagement_level"] = "LOW"
        
        return network
    
    def generate_behavioral_report(self, profile_data: Dict) -> str:
        """Generate comprehensive behavioral analysis report"""
        sentiment = self.analyze_sentiment(profile_data.get("investment_focus", "") or "")
        behavior = self.analyze_behavioral_patterns(profile_data)
        influence = self.calculate_influence_score(profile_data)
        network = self.analyze_communication_network(profile_data)
        
        report = f"""
================================================================================
BEHAVIORAL ANALYSIS REPORT
Profile: {profile_data.get('full_name', 'Unknown')}
Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
================================================================================

SENTIMENT ANALYSIS:
-------------------
Sentiment: {sentiment['sentiment']}
Score: {sentiment['score']:.2f}
Confidence: {sentiment['confidence']:.1%}
Method: {sentiment['method']}

BEHAVIORAL PATTERNS:
--------------------
Activity Level: {behavior['activity_level']}
Communication Style: {behavior['communication_style']}
Network Behavior: {behavior['network_behavior']}
Risk Behavior: {behavior['risk_behavior']}

INFLUENCE ANALYSIS:
------------------
Influence Score: {influence['influence_score']}/100
Level: {influence['level']}
Factors: {', '.join(influence['factors'])}

COMMUNICATION NETWORK:
----------------------
Channels: {', '.join(network['channels']) if network['channels'] else 'None'}
Primary Channel: {network['primary_channel'] or 'Unknown'}
Network Size: {network['network_size']}
Engagement Level: {network['engagement_level']}
"""
        return report


if __name__ == "__main__":
    # Test sentiment analysis
    print("=" * 80)
    print("SENTIMENT & BEHAVIORAL ANALYSIS SYSTEM")
    print("=" * 80)
    
    analyzer = SentimentAnalysis()
    
    # Test sentiment
    test_text = "This is an excellent investment opportunity with great growth potential"
    sentiment = analyzer.analyze_sentiment(test_text)
    print(f"\n✅ Sentiment Analysis:")
    print(f"  Text: {test_text}")
    print(f"  Sentiment: {sentiment['sentiment']}")
    print(f"  Score: {sentiment['score']:.2f}")
    
    # Test behavioral patterns
    sample_profile = {
        "full_name": "John Investor",
        "is_investor": True,
        "is_ceo": False,
        "profile_completeness": 85,
        "email": "john@example.com",
        "linkedin_url": "https://linkedin.com/in/john",
        "twitter_url": "https://twitter.com/john",
        "country": "United States",
        "investment_focus": "Technology startups"
    }
    
    behavior = analyzer.analyze_behavioral_patterns(sample_profile)
    print(f"\n✅ Behavioral Patterns:")
    for key, value in behavior.items():
        print(f"  {key}: {value}")
    
    influence = analyzer.calculate_influence_score(sample_profile)
    print(f"\n✅ Influence Score:")
    print(f"  Score: {influence['influence_score']}/100")
    print(f"  Level: {influence['level']}")
    
    print("\n✅ Sentiment & behavioral analysis system ready!")




