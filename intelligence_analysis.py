"""
Intelligence Analysis Module - Link Analysis & Relationship Mapping
World-Class Intelligence Consensus System
"""

import sqlite3
from typing import List, Dict, Optional, Tuple, Set
from collections import defaultdict
from datetime import datetime
import json
import hashlib

try:
    from neo4j import GraphDatabase
    NEO4J_AVAILABLE = True
except ImportError:
    NEO4J_AVAILABLE = False
    print("⚠️  Neo4j not installed. Using in-memory graph. Install: pip install neo4j")


class LinkAnalysis:
    """
    Link Analysis & Relationship Mapping System
    Maps relationships between people, companies, and entities
    """
    
    def __init__(self, people_db_path: str = "global_people.db", 
                 companies_db_path: str = "global_companies.db",
                 neo4j_uri: Optional[str] = None,
                 neo4j_user: Optional[str] = None,
                 neo4j_password: Optional[str] = None):
        self.people_db = people_db_path
        self.companies_db = companies_db_path
        self.neo4j_available = NEO4J_AVAILABLE and neo4j_uri is not None
        
        if self.neo4j_available:
            self.driver = GraphDatabase.driver(neo4j_uri, auth=(neo4j_user, neo4j_password))
        else:
            # In-memory graph for fallback
            self.graph = defaultdict(set)  # entity -> set of connected entities
            self.relationships = []  # List of (source, target, relationship_type, weight)
        
        self.entity_cache = {}
    
    def _get_entity_id(self, entity_type: str, entity_data: Dict) -> str:
        """Generate unique entity ID"""
        if entity_type == "person":
            # Use email, LinkedIn, or name+location
            identifier = entity_data.get("email") or entity_data.get("linkedin_url") or \
                        f"{entity_data.get('full_name', '')}_{entity_data.get('country', '')}"
        elif entity_type == "company":
            identifier = entity_data.get("name") or entity_data.get("website") or \
                        f"{entity_data.get('name', '')}_{entity_data.get('country', '')}"
        else:
            identifier = str(entity_data)
        
        return hashlib.md5(f"{entity_type}:{identifier}".encode()).hexdigest()
    
    def add_relationship(self, source_type: str, source_data: Dict,
                        target_type: str, target_data: Dict,
                        relationship_type: str, weight: float = 1.0,
                        metadata: Optional[Dict] = None):
        """Add a relationship between two entities"""
        source_id = self._get_entity_id(source_type, source_data)
        target_id = self._get_entity_id(target_type, target_data)
        
        if self.neo4j_available:
            with self.driver.session() as session:
                session.write_transaction(self._create_neo4j_relationship,
                                         source_type, source_id, source_data,
                                         target_type, target_id, target_data,
                                         relationship_type, weight, metadata)
        else:
            # In-memory storage
            self.graph[source_id].add((target_id, relationship_type, weight))
            self.graph[target_id].add((source_id, relationship_type, weight))
            self.relationships.append({
                "source_id": source_id,
                "source_type": source_type,
                "target_id": target_id,
                "target_type": target_type,
                "relationship_type": relationship_type,
                "weight": weight,
                "metadata": metadata or {},
                "timestamp": datetime.now().isoformat()
            })
    
    def _create_neo4j_relationship(self, tx, source_type, source_id, source_data,
                                  target_type, target_id, target_data,
                                  relationship_type, weight, metadata):
        """Create relationship in Neo4j"""
        # Create source node
        tx.run(f"""
            MERGE (s:{source_type} {{id: $source_id}})
            SET s += $source_data
        """, source_id=source_id, source_data=source_data)
        
        # Create target node
        tx.run(f"""
            MERGE (t:{target_type} {{id: $target_id}})
            SET t += $target_data
        """, target_id=target_id, target_data=target_data)
        
        # Create relationship
        tx.run(f"""
            MATCH (s:{source_type} {{id: $source_id}})
            MATCH (t:{target_type} {{id: $target_id}})
            MERGE (s)-[r:{relationship_type} {{weight: $weight}}]->(t)
            SET r.metadata = $metadata, r.timestamp = $timestamp
        """, source_id=source_id, target_id=target_id, weight=weight,
              metadata=json.dumps(metadata or {}), timestamp=datetime.now().isoformat())
    
    def build_relationships_from_database(self):
        """Build relationship graph from existing databases"""
        print("🔗 Building relationship graph from databases...")
        
        # Connect to databases
        people_conn = sqlite3.connect(self.people_db)
        people_conn.row_factory = sqlite3.Row
        people_cursor = people_conn.cursor()
        
        companies_conn = sqlite3.connect(self.companies_db)
        companies_conn.row_factory = sqlite3.Row
        companies_cursor = companies_conn.cursor()
        
        relationships_created = 0
        
        # Person -> Company relationships (work, founder, CEO, CFO)
        print("  • Mapping person-company relationships...")
        people_cursor.execute("SELECT * FROM profiles WHERE company IS NOT NULL")
        for person in people_cursor.fetchall():
            person_data = dict(person)
            company_name = person_data.get("company")
            
            if company_name:
                companies_cursor.execute(
                    "SELECT * FROM companies WHERE name = ? LIMIT 1",
                    (company_name,)
                )
                company = companies_cursor.fetchone()
                
                if company:
                    company_data = dict(company)
                    role = "employee"
                    if person_data.get("is_founder"):
                        role = "founder"
                    elif person_data.get("is_ceo"):
                        role = "ceo"
                    elif person_data.get("is_cfo"):
                        role = "cfo"
                    
                    self.add_relationship(
                        "person", person_data,
                        "company", company_data,
                        role, weight=1.0,
                        metadata={"job_title": person_data.get("job_title")}
                    )
                    relationships_created += 1
        
        # Investor -> Company relationships
        print("  • Mapping investor-company relationships...")
        people_cursor.execute("""
            SELECT p.*, ip.company_name, ip.investment_amount, ip.investment_date
            FROM profiles p
            JOIN investment_portfolio ip ON p.profile_id = ip.profile_id
        """)
        for row in people_cursor.fetchall():
            person_data = dict(row)
            company_name = row["company_name"]
            
            companies_cursor.execute(
                "SELECT * FROM companies WHERE name = ? LIMIT 1",
                (company_name,)
            )
            company = companies_cursor.fetchone()
            
            if company:
                company_data = dict(company)
                self.add_relationship(
                    "person", person_data,
                    "company", company_data,
                    "investor", weight=float(row.get("investment_amount", 0) or 0),
                    metadata={
                        "investment_date": row.get("investment_date"),
                        "amount": row.get("investment_amount")
                    }
                )
                relationships_created += 1
        
        # Person -> Person relationships (same company, same industry, etc.)
        print("  • Mapping person-person relationships...")
        people_cursor.execute("""
            SELECT p1.*, p2.*
            FROM profiles p1
            JOIN profiles p2 ON p1.company = p2.company
            WHERE p1.profile_id != p2.profile_id
            AND p1.company IS NOT NULL
            LIMIT 10000
        """)
        for row in people_cursor.fetchall():
            p1_data = {k: row[k] for k in row.keys() if k.startswith('p1.') or not '.' in k}
            p2_data = {k: row[k] for k in row.keys() if k.startswith('p2.')}
            
            # Clean up keys
            p1_data = {k.replace('p1.', ''): v for k, v in p1_data.items()}
            p2_data = {k.replace('p2.', ''): v for k, v in p2_data.items()}
            
            self.add_relationship(
                "person", p1_data,
                "person", p2_data,
                "colleague", weight=0.5,
                metadata={"shared_company": p1_data.get("company")}
            )
            relationships_created += 1
        
        people_conn.close()
        companies_conn.close()
        
        print(f"✅ Created {relationships_created:,} relationships")
        return relationships_created
    
    def find_shortest_path(self, source_id: str, target_id: str, max_depth: int = 5) -> List[Dict]:
        """Find shortest path between two entities"""
        if self.neo4j_available:
            with self.driver.session() as session:
                result = session.read_transaction(self._find_neo4j_path, source_id, target_id, max_depth)
                return result
        else:
            # BFS for shortest path
            from collections import deque
            queue = deque([(source_id, [source_id])])
            visited = {source_id}
            
            while queue:
                current, path = queue.popleft()
                
                if len(path) > max_depth:
                    continue
                
                if current == target_id:
                    return [{"node_id": node_id, "step": i} for i, node_id in enumerate(path)]
                
                for neighbor, rel_type, weight in self.graph.get(current, []):
                    if neighbor not in visited:
                        visited.add(neighbor)
                        queue.append((neighbor, path + [neighbor]))
            
            return []
    
    def _find_neo4j_path(self, tx, source_id: str, target_id: str, max_depth: int):
        """Find path in Neo4j"""
        result = tx.run("""
            MATCH path = shortestPath((s)-[*1..%d]-(t))
            WHERE s.id = $source_id AND t.id = $target_id
            RETURN path
            LIMIT 1
        """ % max_depth, source_id=source_id, target_id=target_id)
        
        paths = []
        for record in result:
            path = record["path"]
            nodes = []
            for i, node in enumerate(path.nodes):
                nodes.append({
                    "node_id": node["id"],
                    "labels": list(node.labels),
                    "properties": dict(node),
                    "step": i
                })
            paths.append(nodes)
        
        return paths[0] if paths else []
    
    def get_network_centrality(self, entity_id: str) -> Dict:
        """Calculate network centrality metrics for an entity"""
        if self.neo4j_available:
            with self.driver.session() as session:
                result = session.read_transaction(self._get_neo4j_centrality, entity_id)
                return result
        else:
            # Calculate degree centrality
            connections = len(self.graph.get(entity_id, []))
            total_entities = len(self.graph)
            degree_centrality = connections / max(total_entities - 1, 1)
            
            return {
                "degree_centrality": degree_centrality,
                "connections": connections,
                "influence_score": degree_centrality * 100
            }
    
    def _get_neo4j_centrality(self, tx, entity_id: str):
        """Get centrality metrics from Neo4j"""
        result = tx.run("""
            MATCH (n {id: $entity_id})
            OPTIONAL MATCH (n)-[r]-()
            RETURN 
                count(DISTINCT r) as connections,
                count(DISTINCT startNode(r)) + count(DISTINCT endNode(r)) as total_nodes
        """, entity_id=entity_id)
        
        record = result.single()
        if record:
            connections = record["connections"] or 0
            total_nodes = record["total_nodes"] or 1
            degree_centrality = connections / max(total_nodes - 1, 1)
            
            return {
                "degree_centrality": degree_centrality,
                "connections": connections,
                "influence_score": degree_centrality * 100
            }
        
        return {"degree_centrality": 0, "connections": 0, "influence_score": 0}
    
    def detect_communities(self, min_community_size: int = 3) -> List[Dict]:
        """Detect communities/clusters in the network"""
        # Simple community detection based on shared connections
        communities = []
        visited = set()
        
        for entity_id in self.graph.keys():
            if entity_id in visited:
                continue
            
            # BFS to find connected component
            community = []
            queue = [entity_id]
            visited.add(entity_id)
            
            while queue:
                current = queue.pop(0)
                community.append(current)
                
                for neighbor, _, _ in self.graph.get(current, []):
                    if neighbor not in visited:
                        visited.add(neighbor)
                        queue.append(neighbor)
            
            if len(community) >= min_community_size:
                communities.append({
                    "community_id": len(communities),
                    "size": len(community),
                    "members": community[:10],  # Limit for display
                    "total_members": len(community)
                })
        
        return communities
    
    def get_entity_relationships(self, entity_id: str, limit: int = 50) -> List[Dict]:
        """Get all relationships for an entity"""
        relationships = []
        
        if self.neo4j_available:
            with self.driver.session() as session:
                result = session.read_transaction(self._get_neo4j_relationships, entity_id, limit)
                return result
        else:
            for rel in self.relationships:
                if rel["source_id"] == entity_id or rel["target_id"] == entity_id:
                    relationships.append(rel)
                    if len(relationships) >= limit:
                        break
        
        return relationships
    
    def _get_neo4j_relationships(self, tx, entity_id: str, limit: int):
        """Get relationships from Neo4j"""
        result = tx.run("""
            MATCH (n {id: $entity_id})-[r]-(connected)
            RETURN 
                type(r) as relationship_type,
                labels(connected) as target_type,
                properties(connected) as target_data,
                r.weight as weight,
                r.metadata as metadata
            LIMIT $limit
        """, entity_id=entity_id, limit=limit)
        
        relationships = []
        for record in result:
            relationships.append({
                "relationship_type": record["relationship_type"],
                "target_type": record["target_type"][0] if record["target_type"] else "unknown",
                "target_data": record["target_data"],
                "weight": record["weight"],
                "metadata": json.loads(record["metadata"]) if record["metadata"] else {}
            })
        
        return relationships
    
    def close(self):
        """Close connections"""
        if self.neo4j_available and hasattr(self, 'driver'):
            self.driver.close()


if __name__ == "__main__":
    # Test the link analysis system
    print("=" * 80)
    print("INTELLIGENCE ANALYSIS - LINK ANALYSIS SYSTEM")
    print("=" * 80)
    
    analyzer = LinkAnalysis()
    
    # Build relationships from database
    relationships = analyzer.build_relationships_from_database()
    
    print(f"\n✅ Relationship graph built: {relationships:,} relationships")
    print("\n📊 Network Statistics:")
    print(f"  • Total entities: {len(analyzer.graph):,}")
    print(f"  • Total relationships: {len(analyzer.relationships):,}")
    
    # Detect communities
    communities = analyzer.detect_communities()
    print(f"\n🔗 Communities detected: {len(communities)}")
    for i, community in enumerate(communities[:5]):
        print(f"  • Community {i+1}: {community['total_members']} members")
    
    analyzer.close()
    print("\n✅ Link analysis system ready!")




