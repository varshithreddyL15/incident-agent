import { useState, useEffect } from 'react';

export default function CostDashboard({ response, history }) {
  const totalCost = history.reduce((sum, r) => sum + (r.cost_usd || 0), 0);

  return (
    <div className="cost-dashboard">
      <h3>cascadeflow Metrics</h3>
      {response && (
        <>
          <div className="metric">
            <span>Model Used</span>
            <strong>{response.model_used}</strong>
          </div>
          <div className="metric">
            <span>This Query Cost</span>
            <strong>${response.cost_usd?.toFixed(4)}</strong>
          </div>
          <div className="metric">
            <span>Total Session Cost</span>
            <strong>${totalCost.toFixed(4)}</strong>
          </div>
          <div className="metric">
            <span>Queries This Session</span>
            <strong>{history.length}</strong>
          </div>
        </>
      )}
    </div>
  );
}