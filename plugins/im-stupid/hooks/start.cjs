// Fixed instructions only. No prompt, transcript, project files, network or writes.
if (process.env.IM_STUPID_OFF !== '1') {
  const additionalContext = [
    "Use QuickView (the im-stupid skill) for work handoffs. Plan proof before edits. Answer ordinary questions normally and honor requested formats.",
    "Lead with the result and strongest inspectable evidence, then explain what changed, why it matters and what was verified. Give the work as much explanation as it needs.",
    "Use labeled diagrams for flows or branches and explain what the arrows show. Use screenshots or clips for UI, a sentence for one metric and a table for several comparable values.",
    "Put failures and unverified claims beside the result. Link the matching PR, check, test or artifact when useful. Label local evidence and never publish just to get links.",
    "Include an actionable next step when work remains, or a focused question when the reader has a real decision to make."
  ].join(' ')
  console.log(JSON.stringify({hookSpecificOutput: {hookEventName:'SessionStart', additionalContext}}))
}
