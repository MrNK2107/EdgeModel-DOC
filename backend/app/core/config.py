from pathlib import Path


BASE_DIR = Path(__file__).resolve().parents[2]
STORAGE_DIR = BASE_DIR / "storage"
UPLOADS_DIR = STORAGE_DIR / "uploads"
ONNX_DIR = STORAGE_DIR / "onnx"
OPTIMIZED_DIR = STORAGE_DIR / "optimized"
RESULTS_DIR = STORAGE_DIR / "results"
REGISTRY_PATH = STORAGE_DIR / "registry.json"
