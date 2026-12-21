// Fixed instructions only. No prompt, transcript, project files, network or writes.
if (process.env.SHOW_ME_OFF !== '1' && process.env.IM_STUPID_OFF !== '1') {
  const additionalContext = [
    "Use the show-me skill for work handoffs. Plan evidence before edits. Honor requested formats and answer ordinary questions normally.",
    "Open with a compact two-column table, Finish and Why. Bold the actual outcome and link matching evidence. Cite the prompt, issue, or plan in the Why cell. Label inferred scope. Distinguish merged from deployed.",
    "Put the strongest visual directly below the table when useful. If no visual fits, go straight to proof bullets. Give each proof item a parent bullet and use indented sub-bullets for observations, checks, or gaps. Put reasons and matching links under the item they explain.",
    "Keep the evidence inline without its own heading. End with one **Next** line when a concrete follow-up or decision remains. Never publish just to get a link."
  ].join(' ')
  console.log(JSON.stringify({hookSpecificOutput: {hookEventName:'SessionStart', additionalContext}}))
}
