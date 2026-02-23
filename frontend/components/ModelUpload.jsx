"use client"

import { useState } from "react"


const API_BASE = process.env.NEXT_PUBLIC_API_BASE || "http://localhost:8000"


export default function ModelUpload({ onUploaded }) {
  const [file, setFile] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState("")

  const submit = async () => {
    if (!file) {
      return
    }
    setLoading(true)
    setError("")
    try {
      const formData = new FormData()
      formData.append("file", file)
      const res = await fetch(`${API_BASE}/upload-model`, {
        method: "POST",
        body: formData
      })
      if (!res.ok) {
        throw new Error("Upload failed")
      }
      const data = await res.json()
      onUploaded(data.model_id)
    } catch (err) {
      setError(err instanceof Error ? err.message : "Upload failed")
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="row">
      <input
        className="file-input"
        type="file"
        accept=".onnx,.pt"
        onChange={(event) => setFile(event.target.files?.[0] || null)}
      />
      <button
        onClick={submit}
        disabled={!file || loading}
        className="btn btn-primary"
      >
        {loading ? "Uploading..." : "Upload Model"}
      </button>
      {error ? <span className="error-text">{error}</span> : null}
    </div>
  )
}
