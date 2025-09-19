import React, { useEffect, useState } from 'react'
import SetupWizard from './components/SetupWizard'
import PromptPlanner from './components/PromptPlanner'
import PlanEditor from './components/PlanEditor'
import RunPanel from './components/RunPanel'
import ApprovalsBar from './components/ApprovalsBar'
import { apiCompile, apiExecute, apiValidate } from './lib/api'
import type { ExecuteResult, Plan } from './types'

export default function App(){
const [loading,setLoading]=useState(false)
const [planJSON,setPlanJSON]=useState('')
const [valid,setValid]=useState(false)
const [errors,setErrors]=useState<string[]>([])
const [result,setResult]=useState<ExecuteResult|null>(null)
const [approvalKey,setApprovalKey]=useState<string|null>(null)

useEffect(()=>{ const check=async()=>{ try{ const parsed=JSON.parse(planJSON) as Plan; const res=await apiValidate(parsed); setValid(res.valid); setErrors(res.errors) }catch(e:any){ setValid(false); setErrors([e.message]) } }; if(planJSON.trim()) check() },[planJSON])

async function planFromPrompt(prompt:string){ setLoading(true); setResult(null); setApprovalKey(null); try{ const res=await apiCompile(prompt); setPlanJSON(JSON.stringify(res.plan,null,2)) } catch(e:any){ alert(e.message) } finally{ setLoading(false) } }

async function dryRun(){ try{ const parsed=JSON.parse(planJSON) as Plan; const res=await apiExecute(parsed,true); setResult(res); setApprovalKey(res.approval_key ?? null) } catch(e:any){ alert(e.message) } }
async function goLive(){ try{ const parsed=JSON.parse(planJSON) as Plan; const res=await apiExecute(parsed,false); setResult(res); setApprovalKey(res.approval_key ?? null) } catch(e:any){ alert(e.message) } }

return (
<div className="max-w-6xl mx-auto p-6 space-y-4">
<h1 className="text-2xl font-bold">EAOS — Plan • Simulate • Execute • Heal</h1>
<SetupWizard />
<ApprovalsBar approvalKey={approvalKey} onApproved={goLive} />
<div className="grid grid-cols-1 lg:grid-cols-2 gap-4">
<div className="space-y-4">
<PromptPlanner onPlan={planFromPrompt} loading={loading} />
<RunPanel onDryRun={dryRun} onExecute={goLive} running={false} result={result} />
</div>
<div className="space-y-4">
<PlanEditor planJSON={planJSON} setPlanJSON={setPlanJSON} valid={valid} errors={errors} />
</div>
</div>
<footer className="text-xs text-zinc-500">v1.1 • Playwright • Approvals • Vault</footer>
</div>
)
}
