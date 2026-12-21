// Fixed instructions only. No prompt, transcript, project files, network or writes.
if (process.env.SHOW_ME_OFF !== '1' && process.env.IM_STUPID_OFF !== '1') {
  const additionalContext = [
    "Use the show-me skill for work handoffs. Plan evidence before edits. Honor requested formats and answer ordinary questions normally.",
    "If work is still running, reply with only one or two plain lines starting **Status ping:** and no table. When it is done, open with a compact two-column table, Finish and Source & Scope. Bold the actual outcome and link it. On the right put **From:** (chat, ticket, CI run, or Inferred) and **Scope:** (one-line boundary). Distinguish merged from deployed.",
    "Put the strongest visual directly below the table when useful. If no visual fits, go straight to proof bullets. Give each claim a parent bullet and indented sub-bullets: one-line **Why this approach**, **Checked** with links, **Unverified** gaps. If no reason is recorded, write \"Not recorded\" and never invent one.",
    "Add one **Risk / Undo** line only for stateful or high-impact work, saying what could break and then the exact way back. End with one **Next** move or one **Ask** question, only when real. Skip section headings. Never publish just to get a link."
  ].join(' ')
  console.log(JSON.stringify({hookSpecificOutput: {hookEventName:'SessionStart', additionalContext}}))
}
