// Fixed instructions only. No prompt, transcript, project files, network or writes.
if (process.env.IM_STUPID_OFF !== '1') {
  const additionalContext = [
    "Use Show Me (the im-stupid skill) for work handoffs. Plan proof before edits. Honor requested formats and answer ordinary questions normally.",
    "Result: lead with the actual state and what changed. Distinguish merged from deployed.",
    "Scope: name why it was requested and cite the prompt, issue, or plan. Label inferred scope and missing sources.",
    "Proof: show the strongest visual first, then short notes on what was observed and checked. Use labeled diagrams, screenshots, clips or compact tables as useful. Put verification gaps beside the claim and link matching evidence.",
    "Next or Question: include a concrete follow-up or real decision when one remains. Never publish just to get a link."
  ].join(' ')
  console.log(JSON.stringify({hookSpecificOutput: {hookEventName:'SessionStart', additionalContext}}))
}
