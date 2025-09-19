from __future__ import annotations
from typing import Dict, Any
import paramiko

async def run_ssh(params: Dict[str, Any], log):
    host = params["host"]
    user = params.get("user", "root")
    cmd = params.get("cmd", "echo ok")
    port = int(params.get("port", 22))
    key_path = params.get("key_path")
    password = params.get("password")

    client = paramiko.SSHClient()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    if key_path:
        pkey = paramiko.RSAKey.from_private_key_file(key_path)
        client.connect(host, username=user, port=port, pkey=pkey, timeout=20)
    else:
        client.connect(host, username=user, port=port, password=password, timeout=20)

    stdin, stdout, stderr = client.exec_command(cmd, timeout=60)
    out = stdout.read().decode()
    err = stderr.read().decode()
    code = stdout.channel.recv_exit_status()
    client.close()

    if code != 0:
        raise RuntimeError(f"ssh.run failed ({code}): {err[:200]}")
    log("info", "ssh.run", {"host": host, "code": code})
    return {"host": host, "code": code, "out": out[:2000]}
