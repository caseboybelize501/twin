# Cognitive Digital Twin Engine

A real-time digital twin platform that creates generative models of people, organizations, and physical systems. This system continuously calibrates against real behavior data and provides predictive, simulation, and counterfactual capabilities.

## Overview

Digital twins are not static dashboards—they're living AI models that predict behavior, simulate decisions, and improve by observing reality. By 2029, the most valuable AI asset any organization owns is not a model—it's a calibrated digital twin.

## Key Features

- **Continuous Calibration**: Automatically tunes models against real-world observations
- **Monte Carlo Simulation**: Run thousands of scenarios to understand probability distributions
- **Counterfactual Reasoning**: Understand "what if" scenarios using causal inference
- **Drift Detection**: Alerts when the twin's predictions no longer match reality
- **Narrative Generation**: Human-readable explanations of simulation results
- **Domain Agnostic**: Supports person, organization, and physical system twins

## Architecture


┌─────────────┐    ┌──────────────────┐    ┌──────────────┐
│ Observation │───▶│   Ingestion      │───▶│   Twin Model │
│  Streams    │    │   Pipeline       │    │   Store      │
└─────────────┘    └──────────────────┘    └──────────────┘
                              │              │
                              ▼              ▼
                    ┌──────────────────┐ ┌──────────────┐
                    │ Simulation       │ │ Calibration  │
                    │ Engine           │ │ Engine       │
                    └──────────────────┘ └──────────────┘
                              │              │
                              ▼              ▼
                    ┌──────────────────┐ ┌──────────────┐
                    │ Counterfactual   │ │ Drift        │
                    │ Engine           │ │ Detector     │
                    └──────────────────┘ └──────────────┘
                              │              │
                              ▼              ▼
                    ┌──────────────────┐ ┌──────────────┐
                    │ Narrative        │ │ Simulation   │
                    │ Generator        │ │ API          │
                    └──────────────────┘ └──────────────┘


## System Components

### 1. Twin Model Store
- BehavioralStateModel (current entity state)
- TransitionModel (probability distributions over actions)
- MemoryModel (ChromaDB: episodic + semantic entity memory)
- ParameterStore (calibrated coefficients per domain)

### 2. Core Engines
- SimulationEngine (Monte Carlo)
- CalibrationEngine (prediction vs reality → parameter update)
- CounterfactualEngine (causal intervention)
- DriftDetector (accuracy degradation alert)

### 3. Domain Adapters
- PersonDomainAdapter
- OrganizationDomainAdapter
- PhysicalSystemAdapter

## Quick Start

1. Clone the repository
2. Install dependencies: `pip install -r requirements.txt`
3. Run with Docker Compose: `docker-compose up`
4. Access the API at http://localhost:8000

## API Endpoints

### Twin Management
- `POST /api/twin/create` - Create a new twin
- `POST /api/twin/{id}/observe` - Ingest observation batch
- `GET /api/twin/{id}/state` - Get current twin state

### Simulation
- `POST /api/sim/predict` - Predict next action
- `POST /api/sim/run` - Run Monte Carlo simulation
- `GET /api/sim/{job_id}` - Get simulation results

### Counterfactual
- `POST /api/sim/counterfactual` - Run counterfactual analysis

## Technology Stack

- **Backend**: FastAPI (Python)
- **ML Core**: PyTorch (behavioral state + transition models)
- **Statistics**: NumPy + SciPy (Monte Carlo, distributions, calibration)
- **Causal Inference**: DoWhy (counterfactual reasoning framework)
- **Memory**: ChromaDB (entity episodic + semantic memory)
- **Database**: PostgreSQL (twins, observations, simulation runs)
- **Queue**: Celery + Redis (async simulation jobs)
- **AI**: LLaMA.cpp via http://llama:8000/generate
- **Streaming**: Apache Kafka (high-volume observation stream ingestion)

## Domain Support

The system supports three primary domains through pluggable adapters:

1. **Person Twin** - Behavioral modeling of individuals
2. **Organization Twin** - Business process and decision modeling
3. **Physical System Twin** - IoT and industrial system monitoring

Each domain adapter defines its own action vocabulary, state features, and causal structure.

## Calibration Process

The calibration engine continuously compares twin predictions against observed reality:

1. Fetch predictions made in last window
2. Fetch actual observed actions for same window from Postgres
3. Compute accuracy = correct_predictions / total_predictions
4. If accuracy < 0.75: flag for parameter update
5. Update model parameters using gradient step on TransitionModel
6. Log calibration event with before/after accuracy

## Drift Detection

Rolling 7-day prediction accuracy tracked per twin:

- Accuracy < 0.70 → WARN: twin may be drifting from reality
- Accuracy < 0.55 → CRITICAL: twin requires manual review or retraining
- Accuracy delta 24h < -0.15 → SUDDEN_SHIFT: entity behavior changed abruptly

## Future Enhancements

- Multi-agent simulation capabilities
- Real-time streaming inference
- Advanced causal reasoning with Bayesian networks
- Integration with external data sources
- Web UI dashboard for twin visualization

## License

MIT License