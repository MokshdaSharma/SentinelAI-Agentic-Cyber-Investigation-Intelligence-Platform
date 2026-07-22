import json
import networkx as nx
from typing import List, Dict, Any
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from app.models.complaint import Complaint
from app.models.user import User
import logging
from pathlib import Path

logger = logging.getLogger(__name__)

class GraphIntelligence:
    def __init__(self):
        self.graph = nx.Graph()
        self.load_threat_intelligence()

    def load_threat_intelligence(self):
        """
        Loads synthetic MITRE ATT&CK and CVE data into the graph.
        """
        threat_data_path = Path(__file__).parent.parent.parent.parent / "data" / "raw" / "threat_intelligence.json"
        if not threat_data_path.exists():
            # Fallback path if running from backend root
            threat_data_path = Path("data/raw/threat_intelligence.json")
            
        if not threat_data_path.exists():
            logger.warning(f"Threat intelligence file not found at {threat_data_path}. Graph will only contain DB data.")
            return
            
        try:
            with open(threat_data_path, "r", encoding="utf-8") as f:
                threat_data = json.load(f)
                
            # Add MITRE Tactics
            for tactic in threat_data.get("mitre_tactics", []):
                self.graph.add_node(tactic["id"], type="tactic", name=tactic["name"])
                
            # Add MITRE Techniques
            for technique in threat_data.get("mitre_techniques", []):
                self.graph.add_node(technique["id"], type="technique", name=technique["name"])
                self.graph.add_edge(technique["id"], technique["tactic"], relation="IMPLEMENTS")
                
            # Add CVEs
            for cve in threat_data.get("cve_vulnerabilities", []):
                self.graph.add_node(cve["id"], type="cve", name=cve["name"])
                
            # Add Threat Actors
            for actor in threat_data.get("threat_actors", []):
                self.graph.add_node(actor["id"], type="threat_actor", name=actor["name"])
                
            # Add Relationships
            for rel in threat_data.get("relationships", []):
                self.graph.add_edge(rel["source"], rel["target"], relation=rel["type"])
                
            logger.info("Successfully loaded threat intelligence graph data.")
        except Exception as e:
            logger.error(f"Failed to load threat intelligence: {e}")

    async def build_graph_from_db(self, db: AsyncSession):
        """
        Dynamically build the NetworkX graph from PostgreSQL data to find connections.
        """
        logger.info("Building investigation graph...")
        # Fetch complaints
        result = await db.execute(select(Complaint))
        complaints = result.scalars().all()
        
        for complaint in complaints:
            self.graph.add_node(str(complaint.id), type="complaint", title=complaint.title)
            self.graph.add_node(str(complaint.citizen_id), type="citizen")
            self.graph.add_edge(str(complaint.citizen_id), str(complaint.id), relation="filed")
            
            # If we had extracted entities (like phone numbers, emails), we would link them here
            if complaint.extracted_entities:
                for entity in complaint.extracted_entities.get("phones", []):
                    self.graph.add_node(entity, type="phone")
                    self.graph.add_edge(str(complaint.id), entity, relation="contains")
                    
                # Link complaints directly to MITRE/CVEs if the LLM extracted them!
                for tactic in complaint.extracted_entities.get("mitre_tactics", []):
                    if self.graph.has_node(tactic):
                        self.graph.add_edge(str(complaint.id), tactic, relation="exhibits_tactic")

    def detect_fraud_rings(self) -> List[List[str]]:
        """
        Detect connected components that might indicate organized fraud.
        """
        components = list(nx.connected_components(self.graph))
        # Filter for components that are suspicious (e.g. size > 3)
        suspicious = [list(c) for c in components if len(c) > 3]
        return suspicious

graph_intelligence = GraphIntelligence()
