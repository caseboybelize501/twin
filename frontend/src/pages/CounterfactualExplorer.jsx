import React, { useState } from 'react';

const CounterfactualExplorer = () => {
  const [intervention, setIntervention] = useState({});
  const [counterfactualResults, setCounterfactualResults] = useState(null);
  
  const handleRunCounterfactual = async () => {
    try {
      const response = await fetch('/api/sim/counterfactual', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          twin_id: 'twin_1',
          observed_sequence: [],
          intervention: intervention
        })
      });
      
      const data = await response.json();
      setCounterfactualResults(data);
    } catch (error) {
      console.error('Error running counterfactual:', error);
    }
  };
  
  return (
    <div className="counterfactual-explorer">
      <h1>Counterfactual Explorer</h1>
      
      <div className="intervention-form">
        <h2>Define Intervention</h2>
        <input
          type="text"
          placeholder="Variable to intervene on"
          onChange={(e) => setIntervention({...intervention, variable: e.target.value})}
        />
        <input
          type="text"
          placeholder="Counterfactual value"
          onChange={(e) => setIntervention({...intervention, counterfactual_value: e.target.value})}
        />
        <button onClick={handleRunCounterfactual}>Run Counterfactual</button>
      </div>
      
      {counterfactualResults && (
        <div className="results">
          <h2>Counterfactual Results</h2>
          <pre>{JSON.stringify(counterfactualResults, null, 2)}</pre>
        </div>
      )}
    </div>
  );
};

export default CounterfactualExplorer;