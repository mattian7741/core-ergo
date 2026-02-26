"""Canonical envelope types. Spec: Section 7.3, 7.4. Contract: core-platform/contracts."""

from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class EnvelopeMeta:
    correlation_id: str
    request_id: str | None
    timestamp: str
    schema_version: str
    warnings: list[str] | None = None


@dataclass(frozen=True)
class ErrorDetail:
    code: str
    message: str
    details: Any | None
    retryable: bool


def failure_envelope(
    code: str,
    message: str,
    meta: EnvelopeMeta,
    *,
    details: Any = None,
    retryable: bool = False,
) -> dict[str, Any]:
    return {
        "ok": False,
        "error": {
            "code": code,
            "message": message,
            "details": details,
            "retryable": retryable,
        },
        "meta": {
            "correlation_id": meta.correlation_id,
            "request_id": meta.request_id,
            "timestamp": meta.timestamp,
            "schema_version": meta.schema_version,
        },
    }
