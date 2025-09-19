from __future__ import annotations
from typing import Dict, Any
import smtplib
from email.message import EmailMessage
from ..vault import vault

async def run_email_send(params: Dict[str, Any], log):
    host = params.get("smtp_host", "smtp.gmail.com")
    port = int(params.get("smtp_port", 587))
    user = params.get("smtp_username") or vault.get("smtp_username")
    pw = params.get("smtp_password") or vault.get("smtp_password")
    from_addr = params.get("from_addr") or vault.get("smtp_from")
    to_addr = params.get("to_addr") or vault.get("smtp_to")

    if not (user and pw and from_addr and to_addr):
        raise ValueError("Missing email credentials or addresses")

    msg = EmailMessage()
    msg["From"] = from_addr
    msg["To"] = to_addr
    msg["Subject"] = params.get("subject", "EAOS message")
    msg.set_content(params.get("body", "(no body)"))

    s = smtplib.SMTP(host, port, timeout=30)
    if params.get("use_tls", True):
        s.starttls()
    s.login(user, pw)
    s.send_message(msg)
    s.quit()
    log("info", "email.send", {"to": to_addr})
    return {"to": to_addr, "subject": msg["Subject"]}
