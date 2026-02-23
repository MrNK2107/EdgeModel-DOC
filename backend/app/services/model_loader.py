from pathlib import Path

import torch

from app.core.config import ONNX_DIR


class ModelLoader:
    def __init__(self) -> None:
        ONNX_DIR.mkdir(parents=True, exist_ok=True)

    def detect_type(self, model_path: str | Path) -> str:
        path = Path(model_path)
        suffix = path.suffix.lower()
        if suffix == ".onnx":
            return "onnx"
        if suffix == ".pt":
            return "pt"
        raise ValueError("Unsupported model format")

    def standardize_to_onnx(self, model_path: str | Path) -> Path:
        path = Path(model_path)
        model_type = self.detect_type(path)
        if model_type == "onnx":
            return path
        output_path = ONNX_DIR / f"{path.stem}.onnx"
        return self._export_pt_to_onnx(path, output_path)

    def _export_pt_to_onnx(self, model_path: Path, output_path: Path) -> Path:
        model = self._load_pt_model(model_path)
        dummy_input = torch.randn(1, 3, 224, 224)
        torch.onnx.export(
            model,
            dummy_input,
            str(output_path),
            export_params=True,
            opset_version=17,
            do_constant_folding=True,
            input_names=["input"],
            output_names=["output"],
            dynamic_axes={"input": {0: "batch"}, "output": {0: "batch"}},
        )
        return output_path

    def _load_pt_model(self, model_path: Path) -> torch.nn.Module:
        loaded = torch.load(str(model_path), map_location="cpu")
        if isinstance(loaded, torch.nn.Module):
            loaded.eval()
            return loaded
        scripted = torch.jit.load(str(model_path), map_location="cpu")
        scripted.eval()
        return scripted
