from __future__ import annotations
import json, os
import httpx
from typing import List
from .schemas import Plan, PlanCompileResponse

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "mistral")

SYSTEM = (
    """
You are the EAOS Planner. Convert a user's goal into a minimal, safe Plan JSON (version v1) using only these connectors:
- http.request (url, method, headers?, params?, body?)
- file.write (path, content, encoding?)
- email.send (smtp_host?, smtp_port?, smtp_username?, smtp_password?, from_addr, to_addr, subject, body, use_tls?)
- slack.webhook (webhook_url, text)
- ssh.run (host, user?, port?, key_path? or password?, cmd)
- browser.playwright (start_url?, headless?, actions[] of goto|fill|click|wait_for|screenshot)

Rules:
- Output ONLY JSON (no markdown), Plan schema: version, name, description, steps[].
- Each step: id, title, use, params, risk (low|medium|high), retry {max_attempts, backoff_seconds}, guard {precondition?, postcondition?}, continue_on_error.
- Prefer low risk; mark risky steps high (e.g., mass SSH).
- Use placeholders when details are unknown.
- Keep steps short and verifiable.
"""
).strip()

async def compile_plan_from_prompt(prompt: str) -> PlanCompileResponse:
    async with httpx.AsyncClient(timeout=60) as client:
        resp = await client.post(
            f"{OLLAMA_URL}/api/chat",
            json={
                "model": OLLAMA_MODEL,
                "format": "json",
                "stream": False,
                "messages": [
                    {"role": "system", "content": SYSTEM},
                    {"role": "user", "content": prompt},
                ],
                "options": {"temperature": 0.2},
            },
        )
        resp.raise_for_status()
        data = resp.json()
        content = data.get("message", {}).get("content", "").strip()
        plan_dict = json.loads(content)
        plan = Plan.model_validate(plan_dict)
        warnings: List[str] = []
        return PlanCompileResponse(plan=plan, warnings=warnings)
