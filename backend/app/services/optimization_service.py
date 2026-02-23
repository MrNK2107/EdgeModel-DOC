from pathlib import Path

import onnxruntime as ort
from onnxruntime.quantization import QuantType, quantize_dynamic

from app.core.config import OPTIMIZED_DIR


class OptimizationService:
    def __init__(self) -> None:
        OPTIMIZED_DIR.mkdir(parents=True, exist_ok=True)

    def optimize_graph(self, model_path: str | Path) -> Path:
        model = Path(model_path)
        output_path = OPTIMIZED_DIR / f"{model.stem}_optimized.onnx"
        session_options = ort.SessionOptions()
        session_options.graph_optimization_level = ort.GraphOptimizationLevel.ORT_ENABLE_ALL
        session_options.optimized_model_filepath = str(output_path)
        ort.InferenceSession(str(model), sess_options=session_options, providers=["CPUExecutionProvider"])
        return output_path

    def quantize_model(self, model_path: str | Path) -> Path:
        model = Path(model_path)
        output_path = OPTIMIZED_DIR / f"{model.stem}_int8.onnx"
        quantize_dynamic(str(model), str(output_path), weight_type=QuantType.QInt8)
        return output_path
