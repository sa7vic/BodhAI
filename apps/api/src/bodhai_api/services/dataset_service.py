from __future__ import annotations

from pathlib import Path
import pandas as pd

from bodhai_api.core.errors import DatasetNotFound
from bodhai_api.services.storage import ensure_data_dir


def list_datasets() -> list[tuple[str, str]]:
    """Returns list of (dataset_id, filename)."""
    base = ensure_data_dir()
    items: list[tuple[str, str]] = []
    for p in base.glob("*__*"):
        parts = p.name.split("__", 1)
        if len(parts) == 2:
            items.append((parts[0], parts[1]))
    return sorted(items)


def find_dataset_file(dataset_id: str) -> Path:
    base = ensure_data_dir()
    matches = list(base.glob(f"{dataset_id}__*"))
    if not matches:
        raise DatasetNotFound(f"Dataset not found: {dataset_id}")
    return matches[0]


def load_dataset_df(dataset_id: str) -> pd.DataFrame:
    p = find_dataset_file(dataset_id)
    if p.suffix.lower() == ".csv":
        return pd.read_csv(p)
    if p.suffix.lower() in (".xlsx", ".xls"):
        return pd.read_excel(p)
    raise DatasetNotFound(f"Unsupported dataset format for file: {p.name}")