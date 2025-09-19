import React from 'react'
import type { Plan } from '../types'
export default function PlanEditor({ planJSON, setPlanJSON, valid, errors }:{ planJSON:string, setPlanJSON:(s:string)=>void, valid:boolean, errors:string }){
return (
<div className="card space-y-3">
<div className="flex items-center justify-between">
<h2 className="text-lg font-semibold">2) Review & Edit Plan (JSON)</h2>
<span className={pill ${valid?'border-emerald-500 text-emerald-300':'border-red-500 text-red-300'}}>{valid?'Valid':'Invalid'}</span>
</div>
<textarea className="textarea min-h-[300px] font-mono" value={planJSON} onChange={e=>setPlanJSON(e.target.value)} />
{!valid && <div className="text-red-400 text-sm whitespace-pre-wrap">{errors.join('\n')}</div>}
</div>
)
}
