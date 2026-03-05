import numpy as np
import networkx as nx
from typing import Dict, List, Any

class BaseDomainAdapter:
    def __init__(self):
        self.domain_name = "generic"
        self.action_vocabulary = []
        self.state_feature_schema = {}
        self.outcome_variables = []
    
    def encode_observation(self, raw_event: Dict) -> np.ndarray:
        raise NotImplementedError
    
    def state_transition(self, state: np.ndarray, action: str) -> np.ndarray:
        raise NotImplementedError
    
    def causal_structure(self) -> nx.DiGraph:
        raise NotImplementedError
    
    def decode_action(self, action_idx: int) -> str:
        raise NotImplementedError
    
    def mock_observation_stream(self, n: int) -> List[Dict]:
        raise NotImplementedError