import numpy as np
from typing import Dict, List
from datetime import datetime, timedelta
from src.services.llama import LlamaService

class DriftDetector:
    def __init__(self):
        self.llama_service = LlamaService()
        
    def detect_drift(self, twin_id: str) -> Dict:
        # Fetch accuracy history for last 7 days
        accuracy_history = self._fetch_accuracy_history(twin_id)
        
        if len(accuracy_history) < 7:
            return {}
        
        # Compute rolling average
        recent_7_days = accuracy_history[-7:]
        avg_accuracy = np.mean(recent_7_days)
        
        drift_alert = None
        
        if avg_accuracy < 0.55:
            drift_alert = "CRITICAL"
        elif avg_accuracy < 0.70:
            drift_alert = "WARN"
        
        # Check for sudden shift
        if len(accuracy_history) >= 24:
            recent_24h = accuracy_history[-24:]
            old_24h = accuracy_history[-48:-24]
            
            if np.mean(old_24h) - np.mean(recent_24h) > 0.15:
                drift_alert = "SUDDEN_SHIFT"
        
        if drift_alert:
            # Generate explanation using LLaMA
            explanation = self._generate_drift_explanation(twin_id, accuracy_history)
            
            return {
                "twin_id": twin_id,
                "drift_type": drift_alert,
                "accuracy_current": recent_7_days[-1],
                "accuracy_baseline": np.mean(accuracy_history[:-7]) if len(accuracy_history) > 7 else 0.0,
                "likely_cause": explanation["likely_cause"],
                "recommended_action": explanation["retraining_recommendation"]
            }
        
        return {}
    
    def _fetch_accuracy_history(self, twin_id: str) -> List[float]:
        # Placeholder - fetch from DB
        return [0.85, 0.82, 0.79, 0.76, 0.73, 0.70, 0.68]
    
    def _generate_drift_explanation(self, twin_id: str, accuracy_history: List[float]) -> Dict:
        # In practice, call LLaMA service
        return {
            "likely_cause": "Behavioral patterns have shifted significantly",
            "behavioral_change_hypothesis": "Entity may have adapted to new conditions",
            "retraining_recommendation": "Retrain with recent data",
            "data_gaps_identified": ["Missing recent behavioral events"],
            "urgency": "immediate"
        }