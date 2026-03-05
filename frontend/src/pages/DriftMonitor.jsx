import React, { useState, useEffect } from 'react';

const DriftMonitor = () => {
  const [alerts, setAlerts] = useState([]);
  
  useEffect(() => {
    // Fetch drift alerts
    fetch('/api/twin/drift-alerts')
      .then(res => res.json())
      .then(data => setAlerts(data))
      .catch(err => console.error('Error fetching alerts:', err));
  }, []);
  
  return (
    <div className="drift-monitor">
      <h1>Drift Monitor</h1>
      
      <div className="alerts-list">
        {alerts.map(alert => (
          <div key={alert.twin_id} className={`alert ${alert.drift_type.toLowerCase()}`}>
            <h3>{alert.twin_id}</h3>
            <p>Type: {alert.drift_type}</p>
            <p>Accuracy: {alert.accuracy_current}%</p>
            <p>Recommendation: {alert.recommended_action}</p>
          </div>
        ))}
      </div>
    </div>
  );
};

export default DriftMonitor;