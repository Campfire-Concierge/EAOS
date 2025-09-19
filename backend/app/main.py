from __future__ import annotations
from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from .schemas import (
    PlanCompileRequest, PlanCompileResponse, ValidateRequest, ValidateResponse,
    ExecuteRequest, ExecuteResult, Plan
)
from .planner import compile_plan_from_prompt
from .executor import execute_plan
from .vault import vault
from .policy import approve_key

app = FastAPI(title="EAOS API", version="1.1.0")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"], allow_credentials=True)

@app.get("/health")
async def health():
    return {"status": "ok"}

@app.post("/api/plan/compile", response_model=PlanCompileResponse)
async def plan_compile(req: PlanCompileRequest):
    try:
        return await compile_plan_from_prompt(req.prompt)
    except Exception as e:
        raise HTTPException(400, str(e))

@app.post("/api/plan/validate", response_model=ValidateResponse)
async def plan_validate(req: ValidateRequest):
    try:
        Plan.model_validate(req.plan.model_dump())
        return ValidateResponse(valid=True, errors=[])
    except Exception as e:
        return ValidateResponse(valid=False, errors=[str(e)])

@app.post("/api/plan/execute", response_model=ExecuteResult)
async def plan_execute(req: ExecuteRequest):
    try:
        return await execute_plan(req.plan, dry_run=req.dry_run, auto_heal=req.auto_heal, max_heal_rounds=req.max_heal_rounds)
    except Exception as e:
        raise HTTPException(400, str(e))

@app.post("/api/vault/put")
async def vault_put(name: str = Query(...), value: str = Query(...)):
    try:
        vault.put(name, value)
        return {"ok": True}
    except Exception as e:
        raise HTTPException(400, str(e))

@app.get("/api/vault/get")
async def vault_get(name: str = Query(...)):
    val = vault.get(name)
    return {"value": val}

@app.post("/api/approvals/approve")
async def approvals_approve(approval_key: str = Query(...)):
    approve_key(approval_key)
    return {"ok": True}
