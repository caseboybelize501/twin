import numpy as np
import networkx as nx
from typing import Dict, List
from src.adapters.adapter_interface import BaseDomainAdapter

class PhysicalSystemAdapter(BaseDomainAdapter):
    def __init__(self):
        super().__init__()
        self.domain_name = "physical_system"
        self.action_vocabulary = [
            "maintain", "repair", "upgrade", "replace",
            "monitor", "calibrate", "test", "shutdown",
            "restart", "optimize"
        ]
        self.state_feature_schema = {
            "performance": 1,
            "reliability": 1,
            "efficiency": 1,
            "maintenance_score": 1
        }
        self.outcome_variables = ["failure_probability", "uptime", "cost"]
    
    def encode_observation(self, raw_event: Dict) -> np.ndarray:
        # Encode physical system features
        features = []
        
        for key in ["performance", "reliability", "efficiency", "maintenance_score"]:
            if key in raw_event:
                features.append(float(raw_event[key]))
        
        return np.array(features)
    
    def state_transition(self, state: np.ndarray, action: str) -> np.ndarray:
        # Update physical system state based on action
        new_state = state.copy()
        
        if action == "maintain":
            new_state[0] += 0.02  # performance improves
            new_state[1] += 0.03  # reliability increases
        elif action == "repair":
            new_state[0] += 0.05  # performance improves
            new_state[1] += 0.08  # reliability increases
        elif action == "upgrade":
            new_state[0] += 0.1   # performance significantly improves
            new_state[2] += 0.05  # efficiency increases
        elif action == "replace":
            new_state[0] = 0.9    # performance resets to high
            new_state[1] = 0.8    # reliability resets to high
        
        return np.clip(new_state, 0, 1)
    
    def causal_structure(self) -> nx.DiGraph:
        graph = nx.DiGraph()
        graph.add_edges_from([
            ("performance", "failure_probability"),
            ("reliability", "uptime"),
            ("efficiency", "cost"),
            ("maintenance_score", "performance")
        ])
        return graph
    
    def decode_action(self, action_idx: int) -> str:
        return self.action_vocabulary[action_idx]
    
    def mock_observation_stream(self, n: int) -> List[Dict]:
        # Generate mock physical system data
        import random
        actions = ["maintain", "repair", "upgrade", "replace"]
        return [
            {
                "timestamp": i,
                "action": random.choice(actions),
                "performance": random.random(),
                "reliability": random.random(),
                "efficiency": random.random(),
                "maintenance_score": random.random()
            }
            for i in range(n)
        ]