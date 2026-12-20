# Choose the smallest convincing demonstration

Pick one row by the user's claim. These are examples, never observations to copy. Use the actual evidence, include the failure case and link the relevant [review target](links.md). Keep the normal UI, UX, numbers and system formats for work that crosses categories.

## What the person sees

| Change | How to capture it | What to show | Where to link |
|---|---|---|---|
| Mobile layout | Load the same long label at the narrowest supported width. Keep zoom, font size and data fixed. Include screen edges. | Matched crops of the clipped and readable label with viewport size | Full-size pair and component line |
| Keyboard navigation | Start at the opener. Tab into the dialog, press Escape, then Tab again. Keep focus and key names visible. | Short clip and focus order, including where focus returns | Keyboard test and recording |
| Screen reader | Record the actual spoken output or transcribe it with the screen reader, platform and version. | Action and announcement before and after | Transcript and relevant label or live-region source |
| Loading, empty and error states | Drive slow, empty and failed responses using a controlled fixture. Retry with a working response. | Three labeled frames and a recovery clip | Trace at failure and retry test |
| Copy or localization | Render the same task with old and new wording, long strings and a supported right-to-left locale. | Exact changed sentence in context and a crop of the longest case | Translation lines and locale preview |
| Undo or offline sync | Interrupt a save, restore connectivity, reopen in a second view. For undo, compare the stored value before and after reversal. | Ordered timeline of draft, retry and persisted value | Replay and read-back assertion |

## What the system does

| Change | How to capture it | What to show | Where to link |
|---|---|---|---|
| Bug fix | Run the same failing input on the old and new revisions. Include a nearby input that should stay unchanged. | Expected, before and after for both inputs | Regression test lines and both runs if available |
| Permissions | Use isolated owner and viewer accounts on the same sample record. Attempt the same write and read back the record. | Role, response and stored effect, including the denied case | Policy line and access test |
| API compatibility | Replay a sanitized old client request and a new one. Check fields as well as status. | Two small request/response diffs, with breaking changes prominent | Versioned schema and contract run |
| Webhook or queue | Deliver the same synthetic event twice to a test receiver. Follow both attempts and count durable effects. | Small Mermaid path plus deliveries versus effects | Trace span and deduplication test |
| Migration | Use a disposable snapshot with nulls and duplicates. Compare IDs and field values, then rehearse rollback there. | Counts, missing or changed IDs, unexpected duplicates and restore result | Reconciliation report and migration lines |
| Cache | Repeat cold, warm and after-edit reads on the same key. Check the returned version. | Latency and value version per read | Raw samples and invalidation test |
| Scheduled task | Use a controlled clock around midnight, a skipped interval or a daylight saving transition. | Expected versus actual run times, timezone and duplicate count | Scheduler test and run log |
| CLI or installer | Start in an empty profile. Run a normal command, a bad input and an uninstall. Check leftover state. | Short transcript with exits and remaining files | Command test and relevant job step |

## What shipped or improved

| Change | How to capture it | What to show | Where to link |
|---|---|---|---|
| Rollout or rollback | Inspect the deployed revision and smoke result for each authorized environment. Rehearse rollback only on a disposable target. | Environment, running revision and observed status | Exact deployment and smoke job |
| Feature flag | Exercise off and on with equivalent data. Include the fallback path. | Two states and which cohort actually saw each | Flag decision and preview at that build |
| AI output | Use the same held-out cases, model settings and scoring method. Show one improvement and a remaining miss. | Paired outputs plus correct/total, cost or latency with units | Sanitized examples, rubric and run |
| Dependency or bundle | Build both revisions with matching toolchains and compression. Run a compatibility check. | Version and byte delta beside the compatibility result | Lockfile lines and build report |
| Documentation | Follow the changed instructions from a clean setup and verify the end state. | One sentence diff and resulting output | Heading permalink at the revision and reproduction log |

## How to shoot it

- **Screens.** Frame enough context to identify the screen. Capture untouched frames before adding a callout. Crop both identically. Label the changed region in words. A highlight alone is ambiguous.
- **Motion.** Begin just before the action. Keep the pointer or focus visible, show the input and hold on the result. Aim for 5–15 seconds when the action allows. Keep real wait time for performance claims. Include a short caption and use playback controls.
- **Invisible effects.** Pair the action with a second observable view such as a reopened item, received event or row count. A success banner alone proves only the banner.
- **Sensitive screens.** Prefer seeded data. Hide notifications and unrelated tabs before capture. Inspect thumbnails, traces and audio too. Omit anything that cannot be shared safely.
