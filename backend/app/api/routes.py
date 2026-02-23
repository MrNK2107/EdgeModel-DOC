from pathlib import Path
from uuid import uuid4

import psutil
from fastapi import APIRouter, File, HTTPException, UploadFile
from fastapi.concurrency import run_in_threadpool

from app.core.config import UPLOADS_DIR
from app.models.schemas import BenchmarkResult, SystemStatsResponse, UploadResponse
from app.services.benchmark_service import BenchmarkService
from app.utils.storage import StorageRepository


router = APIRouter()


def _to_benchmark_result(payload: dict) -> BenchmarkResult:
    return BenchmarkResult(
        baseline=payload["baseline"],
        optimized=payload["optimized"],
        quantized=payload["quantized"],
        recommendation=payload["recommendation"],
    )


@router.post("/upload-model", response_model=UploadResponse)
async def upload_model(file: UploadFile = File(...)) -> UploadResponse:
    UPLOADS_DIR.mkdir(parents=True, exist_ok=True)
    model_id = uuid4().hex
    filename = file.filename or "model"
    output_path = UPLOADS_DIR / f"{model_id}_{Path(filename).name}"
    data = await file.read()
    output_path.write_bytes(data)

    storage = StorageRepository()
    storage.save_model_record(
        model_id,
        {
            "model_id": model_id,
            "original_filename": filename,
            "stored_path": str(output_path),
        },
    )
    return UploadResponse(model_id=model_id)


@router.post("/benchmark/{model_id}", response_model=BenchmarkResult)
async def benchmark_model(model_id: str) -> BenchmarkResult:
    storage = StorageRepository()
    record = storage.get_model_record(model_id)
    if not record:
        raise HTTPException(status_code=404, detail="Model not found")

    benchmark_service = BenchmarkService()
    result = await run_in_threadpool(benchmark_service.run, record["stored_path"])
    storage.save_result(model_id, result)
    return _to_benchmark_result(result)


@router.get("/results/{model_id}", response_model=BenchmarkResult)
async def get_results(model_id: str) -> BenchmarkResult:
    storage = StorageRepository()
    result = storage.get_result(model_id)
    if not result:
        raise HTTPException(status_code=404, detail="Result not found")
    return _to_benchmark_result(result)


@router.get("/system-stats", response_model=SystemStatsResponse)
async def system_stats() -> SystemStatsResponse:
    cpu_percent = psutil.cpu_percent(interval=None)
    memory_percent = psutil.virtual_memory().percent
    return SystemStatsResponse(cpu_percent=float(cpu_percent), memory_percent=float(memory_percent))
