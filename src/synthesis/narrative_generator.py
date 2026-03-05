import json
from typing import Dict, List
from src.services.llama import LlamaService

class NarrativeGenerator:
    def __init__(self):
        self.llama_service = LlamaService()
        
    def generate_simulation_narrative(self, simulation_results: Dict, twin_description: str, domain: str) -> Dict:
        prompt = f"You are an analyst explaining a digital twin simulation result. Twin subject: {twin_description}. Domain: {domain}. Simulation scenario: [SCENARIO_DESC]. Simulation results summary: Outcome P50: {simulation_results['trajectories_summary']}. Outcome P90: {simulation_results['outcome_distributions']}. Key decision points identified: [DECISION_POINTS]. Most frequent action sequences: [TOP_SEQUENCES]. Write a plain-English narrative explaining what this simulation predicts. Return JSON: {{\"executive_summary\": \"...\", \"key_predictions\": [], \"critical_decision_points\": [], \"risk_scenarios\": [], \"recommended_interventions\": []}}"
        
        response = self.llama_service.generate(prompt, max_tokens=1024, temperature=0.4)
        
        try:
            return json.loads(response)
        except json.JSONDecodeError:
            return {"error": "Failed to parse LLaMA response"}
    
    def generate_drift_narrative(self, drift_alert: Dict) -> str:
        prompt = f"A digital twin's predictive accuracy has degraded. Twin: {drift_alert['twin_id']}. Accuracy 30 days ago: {drift_alert['accuracy_baseline']}%. Current: {drift_alert['accuracy_current']}%. Recent behavioral changes observed: [CHANGE_SUMMARY]. Drift type: {drift_alert['drift_type']}. Generate a drift analysis. Return JSON: {{\"likely_cause\": \"...\", \"behavioral_change_hypothesis\": \"...\", \"retraining_recommendation\": \"...\", \"data_gaps_identified\": [], \"urgency\": \"immediate|scheduled|monitor\"}}"
        
        response = self.llama_service.generate(prompt, max_tokens=512, temperature=0.3)
        return response
    
    def generate_counterfactual_narrative(self, counterfactual_results: Dict) -> str:
        prompt = f"Explain this counterfactual analysis to a decision-maker. What actually happened: [OBSERVED_SEQUENCE]. Counterfactual intervention: if [VARIABLE] had been [CF_VALUE] instead of [ACTUAL]. Estimated outcome difference: [EFFECT_ESTIMATE] (CI: [CI]). Write a plain-English causal explanation in 150 words. Be precise about what can and cannot be concluded from this analysis."
        
        response = self.llama_service.generate(prompt, max_tokens=400, temperature=0.2)
        return response