import { useState } from 'react';
import { v4 as uuidv4 } from 'uuid';
import LogInput from './components/LogInput';
import ResponsePanel from './components/ResponsePanel';
import MemoryLog from './components/MemoryLog';
import CostDashboard from './components/CostDashboard';
import { analyzeIncident } from './api';
import './App.css';

// Each browser tab gets a unique session ID
const SESSION_ID = uuidv4();

export default function App() {
  const [response, setResponse] = useState(null);
  const [loading, setLoading] = useState(false);
  const [history, setHistory] = useState([]);
  const [error, setError] = useState(null);

  const handleSubmit = async (log, severity) => {
    setLoading(true);
    setError(null);
    try {
      const result = await analyzeIncident(log, SESSION_ID, severity);
      setResponse(result);
      setHistory(prev => [...prev, result]);
    } catch (err) {
      setError('Something went wrong. Check that the backend is running.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="app">
      <header>
        <h1>Incident Response Agent</h1>
        <p>Powered by Hindsight memory + cascadeflow routing</p>
        <span className="session-badge">Session #{SESSION_ID.slice(0, 8)}</span>
      </header>

      <main>
        <div className="left-panel">
          <LogInput onSubmit={handleSubmit} loading={loading} />
          {error && <p className="error">{error}</p>}
        </div>

        <div className="right-panel">
          <ResponsePanel response={response} />
          <MemoryLog
            pastIncidents={response?.similar_past_incidents}
            memoryUpdated={response?.memory_updated}
          />
          <CostDashboard response={response} history={history} />
        </div>
      </main>
    </div>
  );
}