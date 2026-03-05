import numpy as np
from typing import Dict, List, Tuple
from src.models.transition_model import TransitionModel
from src.models.behavioral_state_model import BehavioralStateModel
from src.adapters.adapter_interface import BaseDomainAdapter

class MonteCarloEngine:
    def __init__(self, transition_model: TransitionModel, state_model: BehavioralStateModel):
        self.transition_model = transition_model
        self.state_model = state_model
    
    def run_simulation(self, twin_id: str, scenario_config: Dict, n_steps: int = 100, n_runs: int = 1000) -> Dict:
        # Initialize results
        trajectories = []
        outcome_distributions = {}
        decision_points = []
        
        for run in range(n_runs):
            # Sample initial state
            initial_state = self._sample_initial_state()
            
            # Run simulation
            trajectory = self._run_single_trajectory(initial_state, scenario_config, n_steps)
            trajectories.append(trajectory)
            
            # Aggregate outcomes
            for key, value in trajectory["outcomes"].items():
                if key not in outcome_distributions:
                    outcome_distributions[key] = []
                outcome_distributions[key].append(value)
        
        # Compute percentiles
        summary = {}
        for key, values in outcome_distributions.items():
            summary[key] = {
                "p10": np.percentile(values, 10),
                "p50": np.percentile(values, 50),
                "p90": np.percentile(values, 90)
            }
        
        return {
            "trajectories_summary": summary,
            "outcome_distributions": outcome_distributions,
            "key_decision_points": decision_points
        }
    
    def _sample_initial_state(self) -> np.ndarray:
        # Sample from prior distribution or use current state
        return np.random.randn(128)
    
    def _run_single_trajectory(self, initial_state: np.ndarray, scenario_config: Dict, n_steps: int) -> Dict:
        state = initial_state.copy()
        trajectory = {
            "states": [state.tolist()],
            "actions": [],
            "outcomes": {}
        }
        
        for step in range(n_steps):
            # Sample action
            context = self._generate_context(step, scenario_config)
            action_idx = self.transition_model.sample_action(torch.tensor(state), torch.tensor(context))
            
            # Update state
            new_state = self._transition_state(state, action_idx)
            state = new_state
            
            trajectory["actions"].append(action_idx)
            trajectory["states"].append(state.tolist())
        
        return trajectory
    
    def _generate_context(self, step: int, scenario_config: Dict) -> np.ndarray:
        # Generate context features based on scenario
        return np.random.randn(32)
    
    def _transition_state(self, state: np.ndarray, action_idx: int) -> np.ndarray:
        # Simple transition logic - in practice this would be domain-specific
        return state + np.random.randn(128) * 0.1