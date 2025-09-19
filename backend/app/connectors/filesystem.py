from __future__ import annotations
from typing import Dict, Any
from pathlib import Path

async def run_file_write(params: Dict[str, Any], log):
    path = Path(params["path"]).expanduser()
    content = params.get("content", "")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding=params.get("encoding", "utf-8"))
    log("info", "file.write", {"path": str(path), "bytes": len(content.encode(params.get("encoding","utf-8")))})
    return {"path": str(path)}
