import React from 'react'
import { apiApprove } from '../lib/api'

export default function ApprovalsBar({ approvalKey, onApproved }:{ approvalKey: string|null, onApproved: ()=>void }) {
if (!approvalKey) return null
async function approve() { await apiApprove(approvalKey); onApproved() }
return (
<div className="card border-yellow-800">
<div className="text-yellow-300 font-medium">Approval required for high-risk steps.</div>
<div className="text-sm text-zinc-400 mb-2">Click Approve to allow this exact plan to run live.</div>
<button className="btn" onClick={approve}>Approve Plan</button>
</div>
)
}
