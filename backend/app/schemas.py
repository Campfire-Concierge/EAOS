from __future__ import annotations
from typing import Any, Dict, List, Literal, Optional
from pydantic import BaseModel, Field

Risk = Literal["low", "medium", "high"]

class RetryPolicy(BaseModel):
    max_attempts: int = 2
    backoff_seconds: float = 0.5

class Guard(BaseModel):
    precondition: Optional[str] = None
    postcondition: Optional[str] = None

class Step(BaseModel):
    id: str
    title: str
    use: Literal[
        "http.request",
        "file.write",
        "slack.webhook",
        "email.send",
        "ssh.run",
        "browser.playwright"
    ]
    params: Dict[str, Any] = Field(default_factory=dict)
    risk: Risk = "low"
    retry: RetryPolicy = Field(default_factory=RetryPolicy)
    guard: Guard = Field(default_factory=Guard)
    continue_on_error: bool = False

class Plan(BaseModel):
    version: Literal["v1"] = "v1"
    name: str
    description: str
    steps: List[Step]

class PlanCompileRequest(BaseModel):
    prompt: str

class PlanCompileResponse(BaseModel):
    plan: Plan
    warnings: List[str] = Field(default_factory=list)

class ValidateRequest(BaseModel):
    plan: Plan

class ValidateResponse(BaseModel):
    valid: bool
    errors: List[str] = Field(default_factory=list)

class ExecuteRequest(BaseModel):
    plan: Plan
    dry_run: bool = False
    auto_heal: bool = True
    max_heal_rounds: int = 2

class LogEntry(BaseModel):
    ts: float
    level: Literal["info", "warn", "error"]
    message: str
    data: Optional[Dict[str, Any]] = None

class Patch(BaseModel):
    note: str
    before_plan: Optional[Plan] = None
    after_plan: Optional[Plan] = None
    applied_at_ts: Optional[float] = None

class ExecuteResult(BaseModel):
    success: bool
    dry_run: bool
    logs: List[LogEntry]
    outputs: Dict[str, Any] = Field(default_factory=dict)
    healed: bool = False
    patches: List[Patch] = Field(default_factory=list)
    approvals_required: bool = False
    approval_key: Optional[str] = None
