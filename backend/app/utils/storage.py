import json
from pathlib import Path
from typing import Any

from app.core.config import REGISTRY_PATH, RESULTS_DIR, STORAGE_DIR


class StorageRepository:
    def __init__(self) -> None:
        STORAGE_DIR.mkdir(parents=True, exist_ok=True)
        RESULTS_DIR.mkdir(parents=True, exist_ok=True)
        if not REGISTRY_PATH.exists():
            REGISTRY_PATH.write_text("{}", encoding="utf-8")

    def save_model_record(self, model_id: str, payload: dict[str, Any]) -> None:
        data = self._read_registry()
        data[model_id] = payload
        self._write_registry(data)

    def get_model_record(self, model_id: str) -> dict[str, Any] | None:
        data = self._read_registry()
        return data.get(model_id)

    def save_result(self, model_id: str, payload: dict[str, Any]) -> Path:
        result_path = RESULTS_DIR / f"{model_id}.json"
        result_path.write_text(json.dumps(payload), encoding="utf-8")
        return result_path

    def get_result(self, model_id: str) -> dict[str, Any] | None:
        result_path = RESULTS_DIR / f"{model_id}.json"
        if not result_path.exists():
            return None
        return json.loads(result_path.read_text(encoding="utf-8"))

    def _read_registry(self) -> dict[str, Any]:
        return json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))

    def _write_registry(self, payload: dict[str, Any]) -> None:
        REGISTRY_PATH.write_text(json.dumps(payload), encoding="utf-8")
