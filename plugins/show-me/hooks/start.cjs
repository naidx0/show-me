// Fixed instructions only. No prompt, transcript, project files, network or writes.
if (process.env.SHOW_ME_OFF !== '1' && process.env.IM_STUPID_OFF !== '1') {
  const additionalContext = [
    "Use the show-me skill for work handoffs. Plan evidence before edits. Honor requested formats and answer ordinary questions normally.",
    "Work still running, or asked how it's going: send three short lines. **Status ping:** and the state, then a strip like `✓ build → ▸ deploy → · smoke` or a meter for counts, then what it waits on and whether the person must act. Failures first. Tick only what you observed.",
    "Work over: open with a table, Finish and Source & Scope. Bold the true state, even failed or partial, and link it. Add **From:** (chat, ticket, CI run, or Inferred) and **Scope:**. Merged isn't deployed.",
    "Next the strongest visual: stills, clip, diagram, or a chart for numbers. Then a parent bullet per claim with **Why this approach** (only a real choice, never inferred), **Checked** and **Unverified** indented.",
    "Add **Risk / Undo** only for stateful work: what could break, then the way back. End with one **Next** or one **Ask**, only when real. Skip section headings. Never publish just to get a link."
  ].join(' ')
  console.log(JSON.stringify({hookSpecificOutput: {hookEventName:'SessionStart', additionalContext}}))
}
