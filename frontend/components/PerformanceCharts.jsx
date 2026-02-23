"use client"

import {
  Bar,
  BarChart,
  CartesianGrid,
  Legend,
  ResponsiveContainer,
  Tooltip,
  XAxis,
  YAxis
} from "recharts"


export default function PerformanceCharts({ results }) {
  if (!results) {
    return <div className="placeholder">Charts will appear after benchmark.</div>
  }

  const data = [
    {
      name: "Baseline",
      latency: results.baseline.latency_ms,
      fps: results.baseline.fps,
      cpu: results.baseline.cpu_percent
    },
    {
      name: "Optimized",
      latency: results.optimized.latency_ms,
      fps: results.optimized.fps,
      cpu: results.optimized.cpu_percent
    },
    {
      name: "Quantized",
      latency: results.quantized.latency_ms,
      fps: results.quantized.fps,
      cpu: results.quantized.cpu_percent
    }
  ]

  return (
    <div className="chart-wrap">
      <ResponsiveContainer>
        <BarChart data={data}>
          <CartesianGrid strokeDasharray="3 3" stroke="#30363d" />
          <XAxis dataKey="name" stroke="#e6edf3" />
          <YAxis stroke="#e6edf3" />
          <Tooltip contentStyle={{ background: "#11161d", border: "1px solid #30363d" }} />
          <Legend />
          <Bar dataKey="latency" fill="#1f6feb" name="Latency (ms)" />
          <Bar dataKey="fps" fill="#238636" name="FPS" />
          <Bar dataKey="cpu" fill="#9e6a03" name="CPU (%)" />
        </BarChart>
      </ResponsiveContainer>
    </div>
  )
}
