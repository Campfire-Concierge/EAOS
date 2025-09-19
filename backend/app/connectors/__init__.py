from __future__ import annotations
from typing import Any, Dict

from .http import run_http
from .filesystem import run_file_write
from .email_smtp import run_email_send
from .slack_webhook import run_slack_webhook
from .ssh import run_ssh
from .browser_playwright import run_browser_playwright

REGISTRY = {
    "http.request": run_http,
    "file.write": run_file_write,
    "email.send": run_email_send,
    "slack.webhook": run_slack_webhook,
    "ssh.run": run_ssh,
    "browser.playwright": run_browser_playwright,
}

async def run_connector(kind: str, params: Dict[str, Any], log):
    if kind not in REGISTRY:
        raise ValueError(f"Unknown connector: {kind}")
    return await REGISTRY[kind](params, log)
