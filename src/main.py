from fastapi import FastAPI, HTTPException
from src.api.simulation_api import router as simulation_router
from src.models_db import Base, engine
from src.services.llama import LlamaService
import uvicorn

def create_app():
    app = FastAPI(title="Cognitive Digital Twin Engine", version="0.1.0")
    
    # Create database tables
    Base.metadata.create_all(bind=engine)
    
    # Include routers
    app.include_router(simulation_router, prefix="/api/sim")
    
    @app.get("/health")
    async def health_check():
        return {
            "twins_active": 0,
            "calibration_lag_min": 0,
            "queue_depth": 0
        }
    
    return app

if __name__ == "__main__":
    app = create_app()
    uvicorn.run(app, host="0.0.0.0", port=8000)