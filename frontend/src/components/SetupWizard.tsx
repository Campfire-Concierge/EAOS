import React, { useState } from 'react'
import { vaultPut } from '../lib/api'

export default function SetupWizard(){
const [webhook,setWebhook]=useState('')
const [smtpUser,setSmtpUser]=useState('')
const [smtpPass,setSmtpPass]=useState('')
const [fromAddr,setFromAddr]=useState('')
const [toAddr,setToAddr]=useState('')
const base=(import.meta.env.VITE_API_BASE||'http://localhost:8000
')

async function saveToVault(){
if (webhook) await vaultPut('slack_webhook_default', webhook)
if (smtpUser) await vaultPut('smtp_username', smtpUser)
if (smtpPass) await vaultPut('smtp_password', smtpPass)
if (fromAddr) await vaultPut('smtp_from', fromAddr)
if (toAddr) await vaultPut('smtp_to', toAddr)
alert('Saved!')
}

async function testSlack(){
const plan={version:'v1',name:'Slack Test',description:'',steps:[{id:'s1',title:'ping',use:'slack.webhook',params:{webhook_url:webhook||undefined,text:'EAOS webhook test ✅'},risk:'low',retry:{max_attempts:1,backoff_seconds:0.2},guard:{},continue_on_error:false}]}
await fetch(base+'/api/plan/execute',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({plan})})
alert('Sent! Check Slack.')
}

async function testEmail(){
const plan={version:'v1',name:'Email Test',description:'',steps:[{id:'e1',title:'email',use:'email.send',params:{smtp_username:smtpUser||undefined,smtp_password:smtpPass||undefined,from_addr:fromAddr||undefined,to_addr:toAddr||undefined,subject:'EAOS test',body:'It works ✅'},risk:'low',retry:{max_attempts:1,backoff_seconds:0.2},guard:{},continue_on_error:false}]}
const r=await fetch(base+'/api/plan/execute',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({plan})})
if(!r.ok) alert(await r.text()); else alert('Email sent!')
}

return (
<div className="card space-y-3">
<h2 className="text-lg font-semibold">Quick Setup (No OAuth)</h2>
<div className="grid md:grid-cols-2 gap-4">
<div className="space-y-2">
<h3 className="font-medium">Slack Webhook</h3>
<input className="input" placeholder="https://hooks.slack.com/
..." value={webhook} onChange={e=>setWebhook(e.target.value)} />
<div className="flex gap-2">
<button className="btn" onClick={testSlack} disabled={!webhook}>Send Test</button>
<button className="btn" onClick={saveToVault}>Save</button>
</div>
</div>
<div className="space-y-2">
<h3 className="font-medium">Email SMTP</h3>
<input className="input" placeholder="SMTP username" value={smtpUser} onChange={e=>setSmtpUser(e.target.value)} />
<input className="input" placeholder="SMTP app password" type="password" value={smtpPass} onChange={e=>setSmtpPass(e.target.value)} />
<div className="flex gap-2">
<input className="input" placeholder="from@example.com
" value={fromAddr} onChange={e=>setFromAddr(e.target.value)} />
<input className="input" placeholder="to@example.com
" value={toAddr} onChange={e=>setToAddr(e.target.value)} />
</div>
<div className="flex gap-2">
<button className="btn" onClick={testEmail} disabled={!smtpUser||!smtpPass||!fromAddr||!toAddr}>Send Test</button>
<button className="btn" onClick={saveToVault}>Save</button>
</div>
</div>
</div>
</div>
)
}
