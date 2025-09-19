import type { CompileResponse, ExecuteResult, Plan, ValidateResponse } from '../types'
const BASE = import.meta.env.VITE_API_BASE || 'http://localhost:8000
'

export async function apiCompile(prompt: string): Promise<CompileResponse> {
const r = await fetch(${BASE}/api/plan/compile, { method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify({prompt}) })
if (!r.ok) throw new Error(await r.text())
return r.json()
}
export async function apiValidate(plan: Plan): Promise<ValidateResponse> {
const r = await fetch(${BASE}/api/plan/validate, { method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify({plan}) })
return r.json()
}
export async function apiExecute(plan: Plan, dry_run=false): Promise<ExecuteResult> {
const r = await fetch(${BASE}/api/plan/execute, { method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify({plan, dry_run, auto_heal:true, max_heal_rounds:2}) })
if (!r.ok) throw new Error(await r.text())
return r.json()
}
export async function apiApprove(approval_key: string): Promise<void> {
const r = await fetch(${BASE}/api/approvals/approve?approval_key=${encodeURIComponent(approval_key)}, { method:'POST' })
if (!r.ok) throw new Error(await r.text())
}
export async function vaultPut(name: string, value: string): Promise<void> {
const r = await fetch(${BASE}/api/vault/put?name=${encodeURIComponent(name)}&value=${encodeURIComponent(value)}, { method:'POST' })
if (!r.ok) throw new Error(await r.text())
}
export async function vaultGet(name: string): Promise<string|null> {
const r = await fetch(${BASE}/api/vault/get?name=${encodeURIComponent(name)})
const j = await r.json()
return j.value ?? null
}
