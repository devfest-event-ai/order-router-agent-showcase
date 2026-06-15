import json
import os
from typing import Dict, List, Optional

class SemanticRouter:
    """
    Local Semantic Routing Engine.
    Reduces reliance on expensive LLMs for basic intent classification
    by calculating Cosine Similarity in local memory (under 50ms).
    """
    def __init__(self, config_path: str):
        self.config_path = config_path
        self.threshold = 0.75
        self.routes = {}
        self._load_routes()
        self._initialize_vector_db()

    def _load_routes(self):
        """Loads route configuration from an external JSON file."""
        if not os.path.exists(self.config_path):
            raise FileNotFoundError(f"Route configuration not found at {self.config_path}")
        
        with open(self.config_path, 'r') as f:
            data = json.load(f)
            self.threshold = data.get("similarity_threshold", 0.75)
            for route in data["routes"]:
                self.routes[route["name"]] = {
                    "target_agent": route["target_agent"],
                    "utterances": route["utterances"]
                }

    def _initialize_vector_db(self):
        """Initializes the local Vector Database with utterances."""
        print("[LOG] Initializing local Vector DB with utterances...")
        # In production, we would embed utterances and store them in ChromaDB/FAISS here
        pass

    def resolve_route(self, user_query: str) -> Optional[str]:
        """Finds the target agent based on semantic similarity."""
        print(f"[LOG] Analyzing query: '{user_query}'")
        
        # MOCKING FOR PUBLIC PORTFOLIO
        # In production, this would be the actual cosine similarity score from the vector DB
        mock_score = 0.85 if "pay" in user_query.lower() else 0.40 
        
        if mock_score >= self.threshold:
            target = self.routes.get("billing_support", {}).get("target_agent")
            print(f"[SUCCESS] Route found: {target} (Score: {mock_score})")
            return target
        else:
            print(f"[FALLBACK] Score too low ({mock_score}). Forwarding to default LLM.")
            return None

if __name__ == "__main__":
    # Example usage
    router = SemanticRouter("config/routes_config.example.json")
    router.resolve_route("How do I pay for my subscription?")
    router.resolve_route("What is the weather today?")