import numpy as np
import networkx as nx
from typing import Dict, List
from src.adapters.adapter_interface import BaseDomainAdapter

class OrganizationDomainAdapter(BaseDomainAdapter):
    def __init__(self):
        super().__init__()
        self.domain_name = "organization"
        self.action_vocabulary = [
            "launch_product", "hire_staff", "reduce_budget",
            "expand_market", "improve_process", "invest_research",
            "acquire_company", "restructure", "cut_costs",
            "increase_pricing", "develop_partnership"
        ]
        self.state_feature_schema = {
            "market_share": 1,
            "financial_health": 1,
            "employee_satisfaction": 1,
            "innovation_score": 1
        }
        self.outcome_variables = ["revenue", "profitability", "market_position"]
    
    def encode_observation(self, raw_event: Dict) -> np.ndarray:
        # Encode organization-specific features
        features = []
        
        for key in ["market_share", "financial_health", "employee_satisfaction", "innovation_score"]:
            if key in raw_event:
                features.append(float(raw_event[key]))
        
        return np.array(features)
    
    def state_transition(self, state: np.ndarray, action: str) -> np.ndarray:
        # Update organization's state based on action
        new_state = state.copy()
        
        if action == "launch_product":
            new_state[0] += 0.05  # market share increases
            new_state[1] += 0.03  # financial health improves
        elif action == "hire_staff":
            new_state[2] += 0.02  # employee satisfaction increases
        elif action == "reduce_budget":
            new_state[1] -= 0.05  # financial health decreases
        elif action == "invest_research":
            new_state[3] += 0.04  # innovation score increases
        
        return np.clip(new_state, 0, 1)
    
    def causal_structure(self) -> nx.DiGraph:
        graph = nx.DiGraph()
        graph.add_edges_from([
            ("market_share", "revenue"),
            ("financial_health", "profitability"),
            ("employee_satisfaction", "productivity"),
            ("innovation_score", "market_position")
        ])
        return graph
    
    def decode_action(self, action_idx: int) -> str:
        return self.action_vocabulary[action_idx]
    
    def mock_observation_stream(self, n: int) -> List[Dict]:
        # Generate mock organization behavior data
        import random
        actions = ["launch_product", "hire_staff", "reduce_budget", "invest_research"]
        return [
            {
                "timestamp": i,
                "action": random.choice(actions),
                "market_share": random.random(),
                "financial_health": random.random(),
                "employee_satisfaction": random.random(),
                "innovation_score": random.random()
            }
            for i in range(n)
        ]