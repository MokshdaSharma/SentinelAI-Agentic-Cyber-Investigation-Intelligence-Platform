import networkx as nx
from typing import List, Dict, Any
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from app.models.complaint import Complaint
from app.models.user import User
import logging

logger = logging.getLogger(__name__)

class GraphIntelligence:
    def __init__(self):
        self.graph = nx.Graph()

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

    def detect_fraud_rings(self) -> List[List[str]]:
        """
        Detect connected components that might indicate organized fraud.
        """
        components = list(nx.connected_components(self.graph))
        # Filter for components that are suspicious (e.g. size > 3)
        suspicious = [list(c) for c in components if len(c) > 3]
        return suspicious

graph_intelligence = GraphIntelligence()
