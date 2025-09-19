from __future__ import annotations
import hashlib
from typing import Dict
from .schemas import Plan, Step

APPROVED_KEYS: Dict[str, bool] = {}

def step_needs_approval(step: Step) -> bool:
    return step.risk == "high"

def plan_needs_approval(plan: Plan) -> bool:
    return any(step_needs_approval(s) for s in plan.steps)

def plan_key(plan: Plan) -> str:
    raw = plan.model_dump_json()
    return hashlib.sha256(raw.encode()).hexdigest()

def approve_key(key: str):
    APPROVED_KEYS[key] = True

def is_approved(key: str) -> bool:
    return APPROVED_KEYS.get(key, False)
