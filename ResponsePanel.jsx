export default function ResponsePanel({ response }) {
  if (!response) return (
    <div className="response-panel empty">
      Response will appear here after analysis.
    </div>
  );

  return (
    <div className="response-panel">
      <section>
        <h3>Root Cause</h3>
        <p>{response.analysis}</p>
      </section>
      <section>
        <h3>Suggested Fix</h3>
        <p>{response.suggested_fix}</p>
      </section>
    </div>
  );
}