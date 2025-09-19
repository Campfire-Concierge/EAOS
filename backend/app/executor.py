from __future__ import annotations
import asyncio, time
from typing import Any, Dict, List
from .schemas import Plan, Step, ExecuteResult, LogEntry, Patch
from .connectors import run_connector
from .healer import propose_heal
from .policy import plan_needs_approval, plan_key, is_approved

def _mk_logger(logs: List[LogEntry]):
    def append(level: str, message: str, data: Dict[str, Any] | None = None):
        logs.append(LogEntry(ts=time.time(), level=level, message=message, data=data))
    return append

async def _run_step(step: Step, log) -> Dict[str, Any]:
    attempt = 0
    while True:
        try:
            if step.guard.precondition:
                log("info", f"pre: {step.guard.precondition}")
            out = await run_connector(step.use, step.params, log)
            if step.guard.postcondition:
                log("info", f"post: {step.guard.postcondition}")
            return out
        except Exception as e:
            attempt += 1
            log("error", f"step {step.id} failed ({e.__class__.__name__})", {"error": str(e), "attempt": attempt})
            if attempt >= step.retry.max_attempts:
                if step.continue_on_error:
                    log("warn", f"continuing after failure", {"step": step.id})
                    return {"error": str(e)}
                raise
            await asyncio.sleep(step.retry.backoff_seconds)

async def execute_plan(plan: Plan, *, dry_run: bool = False, auto_heal: bool = True, max_heal_rounds: int = 2) -> ExecuteResult:
    logs: List[LogEntry] = []
    log = _mk_logger(logs)
    outputs: Dict[str, Any] = {}

    log("info", f"Plan: {plan.name}")

    key = plan_key(plan)
    if plan_needs_approval(plan) and not dry_run and not is_approved(key):
        log("warn", "Approval required for high-risk steps", {"approval_key": key})
        return ExecuteResult(success=False, dry_run=dry_run, logs=logs, outputs=outputs, approvals_required=True, approval_key=key)

    if dry_run:
        for s in plan.steps:
            log("info", f"DRYRUN {s.id}: {s.title}", {"use": s.use, "risk": s.risk})
        return ExecuteResult(success=True, dry_run=True, logs=logs, outputs=outputs)

    current = plan
    healed = False

    for heal_round in range(max_heal_rounds + 1):
        try:
            for s in current.steps:
                log("info", f"run {s.id}: {s.title}")
                out = await _run_step(s, log)
                outputs[s.id] = out
            log("info", "Plan complete")
            return ExecuteResult(success=True, dry_run=False, logs=logs, outputs=outputs, healed=healed)
        except Exception:
            if not auto_heal or heal_round == max_heal_rounds:
                return ExecuteResult(success=False, dry_run=False, logs=logs, outputs=outputs, healed=healed)
            log("warn", f"Healing attempt {heal_round+1}")
            patched = await propose_heal(current, logs)
            if not patched:
                return ExecuteResult(success=False, dry_run=False, logs=logs, outputs=outputs, healed=healed)
            from .schemas import Plan as PlanModel
            after = PlanModel.model_validate(patched)
            healed = True
            logs.append(LogEntry(ts=time.time(), level="info", message="Applied heal patch", data=None))
            current = after
