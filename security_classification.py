"""
Government-Grade Security Classification Module
World-Class Intelligence Consensus System
"""

from typing import List, Dict, Optional
from datetime import datetime
from enum import Enum
import json
import hashlib

class SecurityLevel(Enum):
    """Security classification levels"""
    PUBLIC = "PUBLIC"
    CONFIDENTIAL = "CONFIDENTIAL"
    SECRET = "SECRET"
    TOP_SECRET = "TOP_SECRET"

class SecurityClassification:
    """
    Multi-Level Security Classification System
    Implements government-grade security classification
    """
    
    def __init__(self):
        self.classifications = {}
        self.access_controls = {}
        self.audit_log = []
    
    def classify_data(self, data_id: str, data_type: str, 
                     classification: SecurityLevel, 
                     metadata: Optional[Dict] = None) -> Dict:
        """Classify data with security level"""
        classification_record = {
            "data_id": data_id,
            "data_type": data_type,
            "classification": classification.value,
            "classified_by": "system",  # Would be user in real system
            "classified_at": datetime.now().isoformat(),
            "metadata": metadata or {}
        }
        
        self.classifications[data_id] = classification_record
        
        # Log classification
        self._audit_log("CLASSIFY", data_id, classification.value)
        
        return classification_record
    
    def check_access(self, user_id: str, data_id: str, 
                    user_clearance: SecurityLevel) -> bool:
        """Check if user has access to data"""
        if data_id not in self.classifications:
            # Unclassified data - public access
            return True
        
        data_classification = SecurityLevel(self.classifications[data_id]["classification"])
        
        # Access hierarchy: TOP_SECRET > SECRET > CONFIDENTIAL > PUBLIC
        clearance_levels = {
            SecurityLevel.PUBLIC: 0,
            SecurityLevel.CONFIDENTIAL: 1,
            SecurityLevel.SECRET: 2,
            SecurityLevel.TOP_SECRET: 3
        }
        
        user_level = clearance_levels.get(user_clearance, 0)
        data_level = clearance_levels.get(data_classification, 0)
        
        has_access = user_level >= data_level
        
        # Log access attempt
        self._audit_log("ACCESS_CHECK", data_id, 
                       f"User: {user_id}, Clearance: {user_clearance.value}, "
                       f"Result: {'GRANTED' if has_access else 'DENIED'}")
        
        return has_access
    
    def get_classification(self, data_id: str) -> Optional[Dict]:
        """Get classification for data"""
        return self.classifications.get(data_id)
    
    def _audit_log(self, action: str, data_id: str, details: str):
        """Log security events"""
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "action": action,
            "data_id": data_id,
            "details": details
        }
        self.audit_log.append(log_entry)
        
        # Keep only last 10000 entries
        if len(self.audit_log) > 10000:
            self.audit_log = self.audit_log[-10000:]
    
    def get_audit_log(self, limit: int = 100) -> List[Dict]:
        """Get audit log entries"""
        return self.audit_log[-limit:]
    
    def generate_security_report(self) -> str:
        """Generate security classification report"""
        total_classified = len(self.classifications)
        by_level = {}
        
        for record in self.classifications.values():
            level = record["classification"]
            by_level[level] = by_level.get(level, 0) + 1
        
        report = f"""
================================================================================
SECURITY CLASSIFICATION REPORT
Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
================================================================================

CLASSIFICATION SUMMARY:
-----------------------
Total Classified Items: {total_classified:,}

By Security Level:
"""
        for level in SecurityLevel:
            count = by_level.get(level.value, 0)
            report += f"  {level.value}: {count:,}\n"
        
        report += f"\nAUDIT LOG ENTRIES: {len(self.audit_log):,}\n"
        
        return report


if __name__ == "__main__":
    # Test security classification
    print("=" * 80)
    print("SECURITY CLASSIFICATION SYSTEM")
    print("=" * 80)
    
    security = SecurityClassification()
    
    # Classify some data
    security.classify_data("profile_1", "profile", SecurityLevel.CONFIDENTIAL)
    security.classify_data("profile_2", "profile", SecurityLevel.SECRET)
    security.classify_data("profile_3", "profile", SecurityLevel.PUBLIC)
    
    # Check access
    has_access = security.check_access("user_1", "profile_1", SecurityLevel.SECRET)
    print(f"\n✅ Access Check:")
    print(f"  User with SECRET clearance accessing CONFIDENTIAL data: {has_access}")
    
    # Generate report
    report = security.generate_security_report()
    print(report)
    
    print("\n✅ Security classification system ready!")




