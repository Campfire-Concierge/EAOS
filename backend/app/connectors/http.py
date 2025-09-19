from __future__ import annotations
import httpx
from typing import Dict, Any

async def run_http(params: Dict[str, Any], log):
    method = params.get("method", "GET")
    url = params["url"]
    headers = params.get("headers")
    query = params.get("params")
    body = params.get("body")
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.request(method, url, headers=headers, params=query, json=body)
        log("info", f"HTTP {method} {url}", {"status": resp.status_code})
        return {"status": resp.status_code, "text": resp.text[:5000]}
