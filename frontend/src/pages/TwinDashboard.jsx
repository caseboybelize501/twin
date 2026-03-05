import React, { useState, useEffect } from 'react';

const TwinDashboard = () => {
  const [twins, setTwins] = useState([]);
  const [selectedTwin, setSelectedTwin] = useState(null);
  
  useEffect(() => {
    // Fetch twins from API
    fetch('/api/twin')
      .then(res => res.json())
      .then(data => setTwins(data))
      .catch(err => console.error('Error fetching twins:', err));
  }, []);
  
  const handleSelectTwin = (twinId) => {
    setSelectedTwin(twinId);
  };
  
  return (
    <div className="dashboard">
      <h1>Cognitive Digital Twin Dashboard</h1>
      
      <div className="twins-list">
        <h2>Available Twins</h2>
        {twins.map(twin => (
          <div key={twin.id} className="twin-card" onClick={() => handleSelectTwin(twin.id)}>
            <h3>{twin.name}</h3>
            <p>Domain: {twin.domain}</p>
            <p>Status: {twin.status}</p>
          </div>
        ))}
      </div>
      
      {selectedTwin && (
        <div className="twin-details">
          <h2>Selected Twin Details</h2>
          <div className="state-view">
            <h3>Current State</h3>
            <p>Confidence: 95%</p>
            <p>Behavioral Disposition: [Latent Vector]</p>
          </div>
        </div>
      )}
    </div>
  );
};

export default TwinDashboard;