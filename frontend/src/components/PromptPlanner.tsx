import React, { useState } from 'react'
export default function PromptPlanner({ onPlan, loading }: { onPlan: (p:string)=>void, loading:boolean }){
const [prompt,setPrompt]=useState('Monitor my systems, notify Slack, and email a daily digest. Keep it safe.')
return (
<div className="card space-y-3">
<h2 className="text-lg font-semibold">1) Describe your goal</h2>
<textarea className="textarea" value={prompt} onChange={e=>setPrompt(e.target.value)} />
<button className="btn" onClick={()=>onPlan(prompt)} disabled={loading}>{loading?'Planning…':'Plan from Prompt'}</button>
</div>
)
}
