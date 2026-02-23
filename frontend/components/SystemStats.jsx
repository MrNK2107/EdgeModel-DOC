"use client"

import { useEffect, useState } from "react"


const API_BASE = process.env.NEXT_PUBLIC_API_BASE || "http://localhost:8000"


export default function SystemStats() {
  const [stats, setStats] = useState({ cpu_percent: 0, memory_percent: 0 })

  useEffect(() => {
    let active = true
    const load = async () => {
      try {
        const res = await fetch(`${API_BASE}/system-stats`)
        if (!res.ok) {
          return
        }
        const data = await res.json()
        if (active) {
          setStats(data)
        }
      } catch {
      }
    }
    load()
    const interval = setInterval(load, 1200)
    return () => {
      active = false
      clearInterval(interval)
    }
  }, [])

  return (
    <div className="stats-strip">
      <div className="stat-pill">
        <span className="stat-label">CPU</span>
        <span className="stat-value">{stats.cpu_percent.toFixed(2)}%</span>
      </div>
      <div className="stat-pill">
        <span className="stat-label">Memory</span>
        <span className="stat-value">{stats.memory_percent.toFixed(2)}%</span>
      </div>
    </div>
  )
}
