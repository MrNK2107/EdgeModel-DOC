from pathlib import Path

from app.services.model_loader import ModelLoader
from app.services.onnx_benchmark import ONNXBenchmark
from app.services.optimization_service import OptimizationService


class BenchmarkService:
    def __init__(self) -> None:
        self.loader = ModelLoader()
        self.benchmarker = ONNXBenchmark()
        self.optimizer = OptimizationService()

    def run(self, model_path: str | Path) -> dict[str, object]:
        onnx_path = self.loader.standardize_to_onnx(model_path)
        baseline_metrics = self.benchmarker.benchmark(onnx_path)

        optimized_path = self.optimizer.optimize_graph(onnx_path)
        optimized_metrics = self.benchmarker.benchmark(optimized_path)

        quantized_path = self.optimizer.quantize_model(onnx_path)
        quantized_metrics = self.benchmarker.benchmark(quantized_path)

        recommendation = self._recommend(
            baseline_metrics=baseline_metrics,
            optimized_metrics=optimized_metrics,
            quantized_metrics=quantized_metrics,
        )

        return {
            "baseline": baseline_metrics,
            "optimized": optimized_metrics,
            "quantized": quantized_metrics,
            "recommendation": recommendation,
            "artifacts": {
                "onnx": str(onnx_path),
                "optimized": str(optimized_path),
                "quantized": str(quantized_path),
            },
        }

    def _recommend(
        self,
        baseline_metrics: dict[str, float],
        optimized_metrics: dict[str, float],
        quantized_metrics: dict[str, float],
    ) -> str:
        candidates = {
            "baseline": baseline_metrics,
            "optimized": optimized_metrics,
            "quantized": quantized_metrics,
        }
        under_cpu = {
            name: metrics
            for name, metrics in candidates.items()
            if metrics["cpu_percent"] < 70.0
        }
        selected_pool = under_cpu if under_cpu else candidates
        return min(selected_pool, key=lambda item: selected_pool[item]["latency_ms"])
