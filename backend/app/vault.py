from __future__ import annotations
import os, json
from pathlib import Path
from typing import Optional
from cryptography.fernet import Fernet

VAULT_DIR = Path(os.getenv("EAOS_VAULT_DIR", "~/.eaos")).expanduser()
VAULT_FILE = VAULT_DIR / "vault.json"
KEY_FILE = VAULT_DIR / "key"

class Vault:
    def __init__(self):
        VAULT_DIR.mkdir(parents=True, exist_ok=True)
        if KEY_FILE.exists():
            key = KEY_FILE.read_bytes()
        else:
            key = Fernet.generate_key()
            KEY_FILE.write_bytes(key)
        self._f = Fernet(key)

    def _read(self) -> dict:
        if not VAULT_FILE.exists():
            return {}
        return json.loads(self._f.decrypt(VAULT_FILE.read_bytes()).decode())

    def _write(self, data: dict):
        VAULT_FILE.write_bytes(self._f.encrypt(json.dumps(data).encode()))

    def put(self, name: str, value: str):
        data = self._read()
        data[name] = value
        self._write(data)

    def get(self, name: str) -> Optional[str]:
        return self._read().get(name)

vault = Vault()
