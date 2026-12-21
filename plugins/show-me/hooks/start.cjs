// Fixed instructions only. No prompt, transcript, project files, network or writes.
if (process.env.SHOW_ME_OFF !== '1' && process.env.IM_STUPID_OFF !== '1') {
  const additionalContext = [
    "Use the show-me skill for work handoffs. Plan evidence before edits. Honor requested formats and answer ordinary questions normally.",
    "Open with a compact two-column table, What happened and Why. Bold the actual outcome and link matching evidence. Cite the prompt, issue, or plan in the Why cell. Label inferred scope. Distinguish merged from deployed.",
    "Put the strongest visual directly below the table. Then use short notes for observed behavior, checks, and gaps. Bold any finding that changes the takeaway. Link matching evidence near the claim.",
    "Skip standalone Result, Scope, Proof, and Next headings. End with a plain follow-up sentence or a real question when useful. Never publish just to get a link."
  ].join(' ')
  console.log(JSON.stringify({hookSpecificOutput: {hookEventName:'SessionStart', additionalContext}}))
}
