import { useState } from 'react';

export default function LogInput({ onSubmit, loading }) {
  const [log, setLog] = useState('');
  const [severity, setSeverity] = useState('auto');

  const handleSubmit = () => {
    if (!log.trim()) return;
    onSubmit(log, severity);
  };

  return (
    <div className="log-input">
      <h2>Paste Error Log</h2>
      <textarea
        value={log}
        onChange={(e) => setLog(e.target.value)}
        placeholder="Paste your error log here..."
        rows={10}
      />
      <div className="controls">
        <select value={severity} onChange={(e) => setSeverity(e.target.value)}>
          <option value="auto">Auto-detect severity</option>
          <option value="low">Low — fast cheap model</option>
          <option value="high">High — powerful model</option>
        </select>
        <button onClick={handleSubmit} disabled={loading}>
          {loading ? 'Analyzing...' : 'Analyze Incident'}
        </button>
      </div>
    </div>
  );
}