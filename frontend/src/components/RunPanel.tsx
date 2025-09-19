import React from 'react'
import type { ExecuteResult, LogEntry } from '../types'

function LogLine({ e }:{ e:LogEntry }){
const dt=new Date(e.ts*1000).toLocaleTimeString()
const color=e.level==='error'?'text-red-400':e.level==='warn'?'text-yellow-400':'text-zinc-300'
return <div className={flex gap-2 ${color} text-sm}><span className="opacity-70">{dt}</span><span className="uppercase opacity-70">{e.level}</span><span>{e.message}</span></div>
}

export default function RunPanel({ onDryRun, onExecute, running, result }:{ onDryRun:()=>void, onExecute:()=>void, running:boolean, result:ExecuteResult|null }){
return (
<div className="card space-y-3">
<h2 className="text-lg font-semibold">3) Run</h2>
<div className="flex gap-3">
<button className="btn" onClick={onDryRun} disabled={running}>Dry-Run</button>
<button className="btn" onClick={onExecute} disabled={running}>Go Live</button>
</div>
{result && (
<div className="space-y-2">
<div className="text-sm text-zinc-400">Success: {String(result.success)} {result.dry_run && '(dry-run)'} {result.approvals_required && '• approvals required'}</div>
<div className="bg-zinc-950 border border-zinc-800 rounded-lg p-3 space-y-1 max-h-64 overflow-auto">{result.logs.map((e,i)=><LogLine key={i} e={e} />)}</div>
<div>
<h3 className="font-semibold mb-1">Outputs</h3>
<pre className="code bg-zinc-950 border border-zinc-800 rounded-lg p-3 overflow-auto">{JSON.stringify(result.outputs,null,2)}</pre>
</div>
</div>
)}
</div>
)
}
