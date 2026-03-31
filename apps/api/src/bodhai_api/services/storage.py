import os
import uuid
from pathlib import Path
from bodhai_api.core.config import settings


def ensure_data_dir() -> Path:
    p = Path(settings.data_dir)
    p.mkdir(parents=True, exist_ok=True)
    return p


def new_dataset_id() -> str:
    return uuid.uuid4().hex


def dataset_path(dataset_id: str, filename: str) -> Path:
    base = ensure_data_dir()
    safe_name = os.path.basename(filename)
    return base / f"{dataset_id}__{safe_name}"