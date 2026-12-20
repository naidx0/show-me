// Fixed instructions only. No prompt, transcript, project files, network or writes.
if (process.env.IM_STUPID_OFF !== '1') {
  const additionalContext = [
    "Use the im-stupid plugin skill by default for completed work, fixes, designs and progress handoffs.",
    "For changes, plan proof before edits. Skip routine questions and honor any requested format or opt-out.",
    "Lead with one labeled visual that shows what the person can now do. Use matched UI images, a short interaction video, a before/after table for numbers or a small Mermaid flow for systems.",
    "Use plain words. Put failures and missing checks in view. Never imply a check ran from a diagram alone.",
    "When there is a PR, link it and the relevant job or exact test lines at the tested revision. Label local-only evidence. Never publish just to obtain links.",
    "Keep supporting logs behind a link. Aim for 30 words, cap prose at 60 unless required details need more.",
    "Suggest one useful next move only if needed. Avoid repeating the visual in prose."
  ].join(' ')
  console.log(JSON.stringify({hookSpecificOutput: {hookEventName:'SessionStart', additionalContext}}))
}
