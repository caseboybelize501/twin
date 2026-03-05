import numpy as np
from typing import Dict, List

class ScenarioSampler:
    def __init__(self):
        pass
    
    def sample_scenario(self, scenario_config: Dict) -> Dict:
        # Sample from distribution defined in scenario config
        scenario = {}
        
        for param_name, param_def in scenario_config.items():
            if "distribution" in param_def:
                dist_type = param_def["distribution"]
                params = param_def["params"]
                
                if dist_type == "normal":
                    value = np.random.normal(params[0], params[1])
                elif dist_type == "uniform":
                    value = np.random.uniform(params[0], params[1])
                else:
                    value = params[0]
                
                scenario[param_name] = value
            else:
                scenario[param_name] = param_def
        
        return scenario
    
    def sample_multiple_scenarios(self, n_scenarios: int, scenario_config: Dict) -> List[Dict]:
        return [self.sample_scenario(scenario_config) for _ in range(n_scenarios)]