
# Phase 2 - Task 9: JSON-based local data store

import json
import threading
from pathlib import Path
from typing import Any

DATA_FILE = Path(__file__).resolve().parents[2] / "data" / "app_data.json"

_lock = threading.Lock()

DEFAULT_DATA = {
    "employees": [],
    "devices": [],
    "tickets": [],
    "escalations": [],
    "conversations": [],
    "audit_logs": [],
}


def initialize_store() -> None:
    """Create the JSON data file if it does not exist."""
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)

    with _lock:
        if not DATA_FILE.exists():
            DATA_FILE.write_text(
                json.dumps(DEFAULT_DATA, indent=4),
                encoding="utf-8",
            )


def read_data() -> dict[str, Any]:
    """Read all application data."""
    initialize_store()

    with _lock:
        return json.loads(DATA_FILE.read_text(encoding="utf-8"))


def get_records(collection: str) -> list[dict[str, Any]]:
    """Retrieve records from a collection."""
    data = read_data()

    if collection not in DEFAULT_DATA:
        raise ValueError(f"Unknown collection: {collection}")

    return data[collection]


def add_record(collection: str, record: dict[str, Any]) -> dict[str, Any]:
    """Add a record to a collection."""
    if collection not in DEFAULT_DATA:
        raise ValueError(f"Unknown collection: {collection}")

    initialize_store()

    with _lock:
        data = json.loads(DATA_FILE.read_text(encoding="utf-8"))
        data[collection].append(record)

        DATA_FILE.write_text(
            json.dumps(data, indent=4),
            encoding="utf-8",
        )

    return record


def update_record(
    collection: str,
    record_id: str,
    updated_fields: dict[str, Any],
    id_field: str,
) -> dict[str, Any] | None:
    """Update a record using its identifier."""
    if collection not in DEFAULT_DATA:
        raise ValueError(f"Unknown collection: {collection}")

    initialize_store()

    with _lock:
        data = json.loads(DATA_FILE.read_text(encoding="utf-8"))

        for record in data[collection]:
            if record.get(id_field) == record_id:
                record.update(updated_fields)

                DATA_FILE.write_text(
                    json.dumps(data, indent=4),
                    encoding="utf-8",
                )
                return record

    return None
