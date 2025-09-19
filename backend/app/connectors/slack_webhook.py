from __future__ import annotations
import httpx
from typing import Dict, Any

async def run_slack_webhook(params: Dict[str, Any], log):
    url = params.get("webhook_url") or ""
    if not url:
        raise ValueError("Missing webhook_url")
    text = params.get("text", "(empty)")
    async with httpx.AsyncClient(timeout=20) as client:
        resp = await client.post(url, json={"text": text})
        if resp.status_code >= 400:
            raise RuntimeError(f"Slack webhook error {resp.status_code}: {resp.text[:200]}")
        log("info", "slack.webhook", {"status": resp.status_code})
        return {"ok": True}
