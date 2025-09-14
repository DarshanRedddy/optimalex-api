from typing import Any, Dict
from .exceptions import MissingDataError, BadRequestError

REQUIRED_FIELDS = ("situation", "level", "file_type", "data")

def _ensure_present(payload: Dict[str, Any]):
    missing = [k for k in REQUIRED_FIELDS if k not in payload]
    if missing:
        raise MissingDataError(f"Missing field(s): {', '.join(missing)}")

def _as_clean_string(value: Any, field: str) -> str:
    if value is None:
        raise MissingDataError(f"Field '{field}' is required and cannot be null.")
    if not isinstance(value, str):
        raise BadRequestError(f"Field '{field}' must be a string.")
    cleaned = " ".join(value.strip().split())
    if field in ("situation", "level", "file_type") and cleaned == "":
        raise MissingDataError(f"Field '{field}' is required and cannot be empty.")
    return cleaned

def validate_payload(payload: Dict[str, Any]) -> Dict[str, str]:
    _ensure_present(payload)
    situation = _as_clean_string(payload["situation"], "situation").lower()
    level = _as_clean_string(payload["level"], "level").lower()
    file_type = _as_clean_string(payload["file_type"], "file_type").lower()
    data = payload.get("data")
    data = _as_clean_string(str(data) if data is not None else "", "data")
    return {"situation": situation, "level": level, "file_type": file_type, "data": data}
