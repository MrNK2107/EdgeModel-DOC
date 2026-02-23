from pathlib import Path
from time import perf_counter
from typing import Any

import numpy as np
import onnxruntime as ort
import psutil


class ONNXBenchmark:
    def __init__(self, runs: int = 20, warmup_runs: int = 3) -> None:
        self.runs = runs
        self.warmup_runs = warmup_runs

    def load_model(self, model_path: str | Path) -> ort.InferenceSession:
        session_options = ort.SessionOptions()
        session_options.graph_optimization_level = ort.GraphOptimizationLevel.ORT_ENABLE_ALL
        return ort.InferenceSession(str(model_path), sess_options=session_options, providers=["CPUExecutionProvider"])

    def run_inference(self, session: ort.InferenceSession) -> list[np.ndarray]:
        inputs = self._build_inputs(session)
        return session.run(None, inputs)

    def measure_latency(self, session: ort.InferenceSession) -> float:
        for _ in range(self.warmup_runs):
            self.run_inference(session)
        total = 0.0
        for _ in range(self.runs):
            start = perf_counter()
            self.run_inference(session)
            total += perf_counter() - start
        avg_seconds = total / self.runs
        return avg_seconds * 1000

    def calculate_fps(self, latency_ms: float) -> float:
        if latency_ms <= 0:
            return 0.0
        return 1000.0 / latency_ms

    def measure_cpu_usage(self, session: ort.InferenceSession) -> float:
        process = psutil.Process()
        start_wall = perf_counter()
        start_times = process.cpu_times()
        for _ in range(self.runs):
            self.run_inference(session)
        end_times = process.cpu_times()
        elapsed = perf_counter() - start_wall
        if elapsed <= 0:
            return 0.0
        cpu_time = (end_times.user + end_times.system) - (start_times.user + start_times.system)
        logical_cores = max(psutil.cpu_count(logical=True) or 1, 1)
        return max(0.0, min(100.0, (cpu_time / elapsed) * (100.0 / logical_cores)))

    def get_model_size(self, model_path: str | Path) -> float:
        size_bytes = Path(model_path).stat().st_size
        return size_bytes / (1024 * 1024)

    def benchmark(self, model_path: str | Path) -> dict[str, float]:
        session = self.load_model(model_path)
        latency_ms = self.measure_latency(session)
        fps = self.calculate_fps(latency_ms)
        cpu_percent = self.measure_cpu_usage(session)
        model_size_mb = self.get_model_size(model_path)
        return {
            "latency_ms": float(latency_ms),
            "fps": float(fps),
            "cpu_percent": float(cpu_percent),
            "model_size_mb": float(model_size_mb),
        }

    def _build_inputs(self, session: ort.InferenceSession) -> dict[str, Any]:
        input_feed: dict[str, Any] = {}
        for model_input in session.get_inputs():
            shape = [dim if isinstance(dim, int) and dim > 0 else 1 for dim in model_input.shape]
            np_dtype = self._onnx_type_to_numpy(model_input.type)
            input_feed[model_input.name] = np.random.rand(*shape).astype(np_dtype)
        return input_feed

    def _onnx_type_to_numpy(self, onnx_type: str) -> Any:
        mapping = {
            "tensor(float)": np.float32,
            "tensor(float16)": np.float16,
            "tensor(double)": np.float64,
            "tensor(int64)": np.int64,
            "tensor(int32)": np.int32,
            "tensor(int8)": np.int8,
            "tensor(uint8)": np.uint8,
            "tensor(bool)": np.bool_,
        }
        return mapping.get(onnx_type, np.float32)
