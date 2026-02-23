"use client"

import { useMemo, useState } from "react"

import BenchmarkButton from "../components/BenchmarkButton"
import ModelUpload from "../components/ModelUpload"
import PerformanceCharts from "../components/PerformanceCharts"
import ResultsTable from "../components/ResultsTable"
import SystemStats from "../components/SystemStats"


export default function HomePage() {
  const [modelId, setModelId] = useState("")
  const [results, setResults] = useState(null)

  const improvement = useMemo(() => {
    if (!results) {
      return 0
    }
    const baseline = results.baseline.latency_ms
    const best = Math.min(
      results.baseline.latency_ms,
      results.optimized.latency_ms,
      results.quantized.latency_ms
    )
    if (baseline <= 0) {
      return 0
    }
    return ((baseline - best) / baseline) * 100
  }, [results])

  return (
    <main className="page-shell">
      <header className="page-header">
        <h1>EdgeModel Doctor</h1>
        <p>Upload a model and benchmark baseline vs optimized variants.</p>
      </header>
      <SystemStats />
      <div className="dashboard-grid">
        <section className="card card-controls">
          <h2>Run Benchmark</h2>
          <ModelUpload onUploaded={setModelId} />
          <BenchmarkButton modelId={modelId} onResult={setResults} />
          <div className="muted-text">Model ID: {modelId || "None"}</div>
        </section>

        <section className="card card-results">
          <h2>Benchmark Results</h2>
          <ResultsTable results={results} />
          <PerformanceCharts results={results} />
          <div className="summary-badge">Performance improvement: {improvement.toFixed(2)}%</div>
        </section>
      </div>
    </main>
  )
}
