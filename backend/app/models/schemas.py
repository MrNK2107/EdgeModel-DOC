from pydantic import BaseModel


class BenchmarkMetrics(BaseModel):
    latency_ms: float
    fps: float
    cpu_percent: float
    model_size_mb: float


class BenchmarkResult(BaseModel):
    baseline: BenchmarkMetrics
    optimized: BenchmarkMetrics
    quantized: BenchmarkMetrics
    recommendation: str


class UploadResponse(BaseModel):
    model_id: str


class SystemStatsResponse(BaseModel):
    cpu_percent: float
    memory_percent: float
