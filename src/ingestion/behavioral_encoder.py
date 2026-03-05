import numpy as np
from typing import Dict, List

class BehavioralEncoder:
    def __init__(self):
        pass
    
    def encode(self, raw_event: Dict) -> np.ndarray:
        # Example encoding logic - this would be domain-specific
        features = []
        
        # Extract numerical features
        for key in ["timestamp", "value", "count"]:
            if key in raw_event:
                features.append(float(raw_event[key]))
        
        # Encode categorical features using one-hot encoding
        category_features = ["action_type", "status"]
        for cat in category_features:
            if cat in raw_event:
                # Simple hash-based encoding (in practice, use proper one-hot)
                encoded = hash(str(raw_event[cat])) % 1000
                features.append(float(encoded))
        
        return np.array(features)