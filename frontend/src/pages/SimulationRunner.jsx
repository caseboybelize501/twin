import React, { useState } from 'react';

const SimulationRunner = () => {
  const [scenarioConfig, setScenarioConfig] = useState({});
  const [simulationResults, setSimulationResults] = useState(null);
  
  const handleRunSimulation = async () => {
    try {
      const response = await fetch('/api/sim/run', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          twin_id: 'twin_1',
          scenario: scenarioConfig,
          n_steps: 100,
          n_runs: 1000
        })
      });
      
      const data = await response.json();
      console.log('Simulation job started:', data);
      
      // Poll for results
      const pollResults = async () => {
        const resultResponse = await fetch(`/api/sim/${data.job_id}`);
        const resultData = await resultResponse.json();
        setSimulationResults(resultData);
      };
      
      pollResults();
    } catch (error) {
      console.error('Error running simulation:', error);
    }
  };
  
  return (
    <div className="simulation-runner">
      <h1>Simulation Runner</h1>
      
      <div className="scenario-config">
        <h2>Scenario Configuration</h2>
        <input
          type="text"
          placeholder="Scenario Name"
          onChange={(e) => setScenarioConfig({...scenarioConfig, name: e.target.value})}
        />
        <textarea
          placeholder="Scenario Description"
          onChange={(e) => setScenarioConfig({...scenarioConfig, description: e.target.value})}
        />
        <button onClick={handleRunSimulation}>Run Simulation</button>
      </div>
      
      {simulationResults && (
        <div className="results">
          <h2>Simulation Results</h2>
          <pre>{JSON.stringify(simulationResults, null, 2)}</pre>
        </div>
      )}
    </div>
  );
};

export default SimulationRunner;