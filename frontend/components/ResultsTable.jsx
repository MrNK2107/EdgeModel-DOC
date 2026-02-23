"use client"


export default function ResultsTable({ results }) {
  if (!results) {
    return <div className="placeholder">No benchmark result yet.</div>
  }

  const rows = [
    { name: "Baseline", key: "baseline" },
    { name: "Optimized", key: "optimized" },
    { name: "Quantized", key: "quantized" }
  ]

  return (
    <div>
      <table className="results-table">
        <thead>
          <tr>
            <th>Configuration</th>
            <th>Latency (ms)</th>
            <th>FPS</th>
            <th>CPU (%)</th>
            <th>Size (MB)</th>
          </tr>
        </thead>
        <tbody>
          {rows.map((row) => {
            const metric = results[row.key]
            return (
              <tr key={row.key}>
                <td>{row.name}</td>
                <td>{metric.latency_ms.toFixed(2)}</td>
                <td>{metric.fps.toFixed(2)}</td>
                <td>{metric.cpu_percent.toFixed(2)}</td>
                <td>{metric.model_size_mb.toFixed(2)}</td>
              </tr>
            )
          })}
        </tbody>
      </table>
      <div className="recommendation">Recommendation: <strong>{results.recommendation}</strong></div>
    </div>
  )
}
