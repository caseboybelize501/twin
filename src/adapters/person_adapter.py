import numpy as np
import networkx as nx
from typing import Dict, List
from src.adapters.adapter_interface import BaseDomainAdapter

class PersonDomainAdapter(BaseDomainAdapter):
    def __init__(self):
        super().__init__()
        self.domain_name = "person"
        self.action_vocabulary = [
            "work", "sleep", "exercise", "eat", "socialize",
            "read", "watch", "shop", "travel", "rest"
        ]
        self.state_feature_schema = {
            "energy": 1,
            "stress": 1,
            "happiness": 1,
            "productivity": 1
        }
        self.outcome_variables = ["health", "performance", "satisfaction"]
    
    def encode_observation(self, raw_event: Dict) -> np.ndarray:
        # Encode person-specific features
        features = []
        
        for key in ["energy", "stress", "happiness", "productivity"]:
            if key in raw_event:
                features.append(float(raw_event[key]))
        
        return np.array(features)
    
    def state_transition(self, state: np.ndarray, action: str) -> np.ndarray:
        # Update person's state based on action
        new_state = state.copy()
        
        if action == "work":
            new_state[0] -= 0.1  # energy decreases
            new_state[3] += 0.05 # productivity increases
        elif action == "sleep":
            new_state[0] += 0.2  # energy increases
            new_state[1] -= 0.1  # stress decreases
        elif action == "exercise":
            new_state[0] += 0.1  # energy increases
            new_state[1] -= 0.15 # stress decreases
            new_state[2] += 0.1  # happiness increases
        
        return np.clip(new_state, 0, 1)
    
    def causal_structure(self) -> nx.DiGraph:
        graph = nx.DiGraph()
        graph.add_edges_from([
            ("energy", "productivity"),
            ("stress", "performance"),
            ("happiness", "productivity"),
            ("activity", "energy")
        ])
        return graph
    
    def decode_action(self, action_idx: int) -> str:
        return self.action_vocabulary[action_idx]
    
    def mock_observation_stream(self, n: int) -> List[Dict]:
        # Generate mock person behavior data
        import random
        actions = ["work", "sleep", "exercise", "eat", "socialize"]
        return [
            {
                "timestamp": i,
                "action": random.choice(actions),
                "energy": random.random(),
                "stress": random.random(),
                "happiness": random.random(),
                "productivity": random.random()
            }
            for i in range(n)
        ]