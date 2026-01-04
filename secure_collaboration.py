"""
Secure Collaboration Platform Module
World-Class Intelligence Consensus System
"""

from typing import List, Dict, Optional
from datetime import datetime
from collections import defaultdict
import json
import hashlib

class SecureCollaboration:
    """
    Secure Collaboration Platform
    Multi-agency workspaces with secure sharing
    """
    
    def __init__(self):
        self.workspaces = {}
        self.workspace_members = defaultdict(set)
        self.shared_intelligence = []
        self.messages = []
    
    def create_workspace(self, workspace_id: str, name: str, 
                        agency: str, security_level: str = "CONFIDENTIAL") -> Dict:
        """Create a new collaboration workspace"""
        workspace = {
            "workspace_id": workspace_id,
            "name": name,
            "agency": agency,
            "security_level": security_level,
            "created_at": datetime.now().isoformat(),
            "created_by": "system"
        }
        
        self.workspaces[workspace_id] = workspace
        self.workspace_members[workspace_id] = set()
        
        return workspace
    
    def add_member(self, workspace_id: str, user_id: str, role: str = "member") -> bool:
        """Add member to workspace"""
        if workspace_id not in self.workspaces:
            return False
        
        self.workspace_members[workspace_id].add(user_id)
        return True
    
    def share_intelligence(self, workspace_id: str, intelligence_id: str,
                          intelligence_data: Dict, shared_by: str) -> Dict:
        """Share intelligence in workspace"""
        share_record = {
            "workspace_id": workspace_id,
            "intelligence_id": intelligence_id,
            "intelligence_data": intelligence_data,
            "shared_by": shared_by,
            "shared_at": datetime.now().isoformat()
        }
        
        self.shared_intelligence.append(share_record)
        
        return share_record
    
    def get_workspace_intelligence(self, workspace_id: str) -> List[Dict]:
        """Get all intelligence shared in workspace"""
        return [si for si in self.shared_intelligence 
                if si["workspace_id"] == workspace_id]
    
    def send_message(self, workspace_id: str, from_user: str, 
                    to_user: str, message: str, encrypted: bool = True) -> Dict:
        """Send secure message in workspace"""
        message_record = {
            "workspace_id": workspace_id,
            "from_user": from_user,
            "to_user": to_user,
            "message": message,
            "encrypted": encrypted,
            "sent_at": datetime.now().isoformat()
        }
        
        self.messages.append(message_record)
        
        return message_record
    
    def get_workspace_messages(self, workspace_id: str, user_id: str) -> List[Dict]:
        """Get messages for user in workspace"""
        return [msg for msg in self.messages 
                if msg["workspace_id"] == workspace_id and 
                (msg["from_user"] == user_id or msg["to_user"] == user_id)]
    
    def get_workspace_summary(self, workspace_id: str) -> Dict:
        """Get workspace summary"""
        if workspace_id not in self.workspaces:
            return {}
        
        workspace = self.workspaces[workspace_id]
        members = list(self.workspace_members[workspace_id])
        intelligence = self.get_workspace_intelligence(workspace_id)
        messages = [m for m in self.messages if m["workspace_id"] == workspace_id]
        
        return {
            "workspace": workspace,
            "member_count": len(members),
            "members": members,
            "intelligence_count": len(intelligence),
            "message_count": len(messages)
        }


if __name__ == "__main__":
    # Test secure collaboration
    print("=" * 80)
    print("SECURE COLLABORATION PLATFORM")
    print("=" * 80)
    
    collaboration = SecureCollaboration()
    
    # Create workspace
    workspace = collaboration.create_workspace("ws_1", "Counter-Terrorism Task Force", 
                                              "FBI", "SECRET")
    print(f"\n✅ Workspace Created:")
    print(f"  Name: {workspace['name']}")
    print(f"  Agency: {workspace['agency']}")
    
    # Add members
    collaboration.add_member("ws_1", "user_1")
    collaboration.add_member("ws_1", "user_2")
    
    # Share intelligence
    collaboration.share_intelligence("ws_1", "intel_1", 
                                   {"type": "threat", "level": "HIGH"}, 
                                   "user_1")
    
    # Get summary
    summary = collaboration.get_workspace_summary("ws_1")
    print(f"\n✅ Workspace Summary:")
    print(f"  Members: {summary['member_count']}")
    print(f"  Intelligence Items: {summary['intelligence_count']}")
    
    print("\n✅ Secure collaboration platform ready!")




