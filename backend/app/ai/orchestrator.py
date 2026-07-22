from app.agents.ocr_agent import ocr_agent
from app.agents.rag_agent import rag_agent
from app.graph.networkx_graph import graph_intelligence
import logging

logger = logging.getLogger(__name__)

class AIOrchestrator:
    def process_evidence(self, file_bytes: bytes, file_type: str) -> dict:
        """
        Orchestrate processing of evidence (e.g., OCR for images, Whisper for audio).
        """
        if file_type.startswith("image/"):
            return ocr_agent.extract_text(file_bytes)
        # Handle other types...
        return {}

    def generate_investigation_summary(self, evidence_data: str) -> str:
        prompt = "Summarize the following evidence and suggest investigation steps."
        return rag_agent.generate_summary(evidence_data, prompt)

ai_orchestrator = AIOrchestrator()
