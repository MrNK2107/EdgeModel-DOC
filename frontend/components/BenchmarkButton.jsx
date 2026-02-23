"use client"

import { useState } from "react"


const API_BASE = process.env.NEXT_PUBLIC_API_BASE || "http://localhost:8000"


export default function BenchmarkButton({ modelId, onResult }) {
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState("")

  const runBenchmark = async () => {
    if (!modelId) {
      return
    }
    setLoading(true)
    setError("")
    try {
      const res = await fetch(`${API_BASE}/benchmark/${modelId}`, {
        method: "POST"
      })
      if (!res.ok) {
        throw new Error("Benchmark failed")
      }
      const data = await res.json()
      onResult(data)
    } catch (err) {
      setError(err instanceof Error ? err.message : "Benchmark failed")
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="row">
      <button
        onClick={runBenchmark}
        disabled={!modelId || loading}
        className="btn btn-success"
      >
        {loading ? "Benchmarking..." : "Run Benchmark"}
      </button>
      {error ? <span className="error-text">{error}</span> : null}
    </div>
  )
}
