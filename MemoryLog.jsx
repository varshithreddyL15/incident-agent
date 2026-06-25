export default function MemoryLog({ pastIncidents, memoryUpdated }) {
  return (
    <div className="memory-log">
      <h3>What the Agent Remembered</h3>
      {pastIncidents && pastIncidents.length > 0 ? (
        <ul>
          {pastIncidents.map((incident, i) => (
            <li key={i}>{incident}</li>
          ))}
        </ul>
      ) : (
        <p className="empty-memory">No past incidents recalled yet. Keep feeding it logs.</p>
      )}
      {memoryUpdated && (
        <p className="memory-saved">✅ This incident saved to memory</p>
      )}
    </div>
  );
}