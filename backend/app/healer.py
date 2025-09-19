from __future__ import annotations
import json, os
import httpx
from typing import List, Dict, Any
from .schemas import Plan, LogEntry

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "mistral")

SYSTEM = (
    """
You are the EAOS Healer. Given a failing Plan and logs, return the smallest safe patch as a full Plan JSON.
- Keep version "v1".
- Keep names and descriptions unless clearly wrong.
- Only adjust allowed connector params, risk, retry, or titles.
- Output ONLY valid Plan JSON (no comments).
"""
).strip()

async def propose_heal(plan: Plan, logs: List[LogEntry]) -> Dict[str, Any] | None:
    last_err = None
    for e in reversed(logs):
        if e.level in ("error", "warn"):
            last_err = {"level": e.level, "message": e.message, "data": e.data}
            break
    payload = {"plan": plan.model_dump(), "last_error": last_err}
    async with httpx.AsyncClient(timeout=60) as client:
        resp = await client.post(
            f"{OLLAMA_URL}/api/chat",
            json={
                "model": OLLAMA_MODEL,
                "format": "json",
                "stream": False,
                "messages": [
                    {"role": "system", "content": SYSTEM},
                    {"role": "user", "content": json.dumps(payload)},
                ],
                "options": {"temperature": 0.2},
            },
        )
        resp.raise_for_status()
        data = resp.json()
        content = data.get("message", {}).get("content", "").strip()
        try:
            return json.loads(content)
        except Exception:
            return None
