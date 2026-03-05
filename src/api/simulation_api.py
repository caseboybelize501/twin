from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Dict, Any
from src.simulation.monte_carlo_engine import MonteCarloEngine
from src.simulation.counterfactual_engine import CounterfactualEngine
from src.models.transition_model import TransitionModel
from src.models.behavioral_state_model import BehavioralStateModel
from src.calibration.calibration_engine import CalibrationEngine
from src.models.parameter_store import ParameterStore
import uuid

class PredictionRequest(BaseModel):
    twin_id: str
    context: Dict[str, Any]


class SimulationRequest(BaseModel):
    twin_id: str
    scenario: Dict[str, Any]
    n_steps: int = 100
    n_runs: int = 1000


class CounterfactualRequest(BaseModel):
    twin_id: str
    observed_sequence: list
    intervention: Dict[str, Any]

router = APIRouter(prefix="/sim")

# Initialize components
transition_model = TransitionModel()
state_model = BehavioralStateModel()
monte_carlo_engine = MonteCarloEngine(transition_model, state_model)
counterfactual_engine = CounterfactualEngine()
parameter_store = ParameterStore()
calibration_engine = CalibrationEngine(transition_model, parameter_store)

@router.post("/predict")
async def predict_action(request: PredictionRequest):
    # In practice, this would use the actual twin model
    return {
        "action": "sample_action",
        "probability": 0.8,
        "confidence": 0.95
    }

@router.post("/run")
async def run_simulation(request: SimulationRequest):
    job_id = str(uuid.uuid4())
    
    # In practice, this would queue the simulation job
    # For now, just return job ID
    return {"job_id": job_id}

@router.get("/{job_id}")
async def get_simulation_results(job_id: str):
    # In practice, fetch results from storage
    return {
        "status": "completed",
        "results": {},
        "narrative": "Simulation narrative would be generated here"
    }

@router.post("/counterfactual")
async def run_counterfactual(request: CounterfactualRequest):
    result = counterfactual_engine.run_counterfactual_analysis(
        request.twin_id,
        request.observed_sequence,
        request.intervention
    )
    return result

@router.get("/twins")
async def list_twins():
    # In practice, fetch from database
    return [
        {"id": "twin_1", "name": "Person Twin", "status": "calibrated"},
        {"id": "twin_2", "name": "Organization Twin", "status": "calibrating"}
    ]