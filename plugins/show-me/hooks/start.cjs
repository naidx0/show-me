// Fixed instructions only. No prompt, transcript, project files, network or writes.
if (process.env.SHOW_ME_OFF !== '1' && process.env.IM_STUPID_OFF !== '1') {
  const additionalContext = [
    "Use show-me for work handoffs. Plan evidence before edits. Honor requested formats and answer ordinary questions normally.",
    "Running, or asked how it's going: 3 lines with blank lines between. **Status ping** · state; strip like `✓ build → ▸ deploy → · smoke` or a meter; **Now:** status · **You:** action needed (or **Ask** · if blocked). Failures first. Tick only what you observed.",
    "Work over: open with Finish and Source & Scope. Bold the true state, even failed or partial, and link it. Add **From:** (chat, ticket, CI run, or Inferred) and **Scope:**. Merged isn't deployed.",
    "Next the strongest visual: stills, clip, diagram, or a chart for numbers. Then `Claim | ✓ Checked | ○ Unverified` (short phrases only).",
    "Below, single lines if real: **Why** · (real choice only, never inferred), **Risk / Undo** · (only for stateful work: what could break → way back), then one **Next** · or **Ask** ·. Skip section headings. Never publish just for a link."
  ].join(' ')
  console.log(JSON.stringify({hookSpecificOutput: {hookEventName:'SessionStart', additionalContext}}))
}
