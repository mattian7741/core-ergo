"""Async-first entrypoint template. Spec: Section 1.8 — asyncio.run() at root."""

import asyncio
import uuid
from ergo.logging import LogContext, create_log_entry

SERVICE_NAME = "core-ergo"
VERSION = "0.1.0"


async def main() -> None:
    correlation_id = str(uuid.uuid4())
    ctx = LogContext(correlation_id=correlation_id)
    line = create_log_entry("info", "Async entrypoint started", ctx, SERVICE_NAME, VERSION)
    print(line, flush=True)
    await asyncio.sleep(0)
    line = create_log_entry("info", "Async entrypoint finished", ctx, SERVICE_NAME, VERSION)
    print(line, flush=True)


if __name__ == "__main__":
    asyncio.run(main())
