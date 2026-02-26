"""Structured logging contract. Spec: Section 3.1.1, 3.1.2. Contract: core-platform/contracts."""

from dataclasses import dataclass
from datetime import datetime, timezone
import json


@dataclass
class LogContext:
    correlation_id: str
    request_id: str | None = None
    tenant_id: str | None = None
    app_domain: str | None = None
    error_code: str | None = None


def create_log_entry(
    level: str,
    message: str,
    context: LogContext,
    service_name: str,
    version: str,
    **extra: str | None,
) -> str:
    entry: dict[str, str | None] = {
        "level": level,
        "timestamp": datetime.now(tz=timezone.utc).isoformat(),
        "service_name": service_name,
        "version": version,
        "correlation_id": context.correlation_id,
        "message": message,
    }
    if context.request_id is not None:
        entry["request_id"] = context.request_id
    if context.tenant_id is not None:
        entry["tenant_id"] = context.tenant_id
    if context.app_domain is not None:
        entry["app_domain"] = context.app_domain
    if context.error_code is not None:
        entry["error_code"] = context.error_code
    for k, v in extra.items():
        if v is not None:
            entry[k] = v
    return json.dumps(entry)
