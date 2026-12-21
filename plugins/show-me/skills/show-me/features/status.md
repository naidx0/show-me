# Status pings

Send one when the state changes, when something fails, or when asked. Each needs the state, its visual strip, and **Now** / **You** (or **Ask** when blocked). These are illustrations. Use what you observed.

## Ordered steps

> **Status ping** · Deploying `a1b2c3d` (step 3 of 5)
>
> `✓ build → ✓ migrate → ▸ rollout → · smoke → · promote`
>
> **Now:** Waiting on rollout health check · **You:** Nothing needed.

## Countable work

Run `python3 "$SKILL/scripts/chart.py" meter 312 480 items` for the bar.

> **Status ping** · Backfilling orders
>
> `█████████████░░░░░░░` 312 / 480 items (65%)
>
> **Now:** 0 errors, ~14 min left at current rate · **You:** Nothing needed.

## Parallel jobs with a failure

The failure leads. Don't wait for the slow jobs before saying so.

> **Status ping** · `e2e` failed, 1 check still running
>
> `✗ e2e · ✓ lint · ✓ unit · ▸ windows`
>
> **Now:** `e2e` timed out waiting for “Saved” in `profile.spec.ts`; reproducing locally · **You:** Nothing yet. [Job]

Past six jobs, count the green ones and name the rest: `✗ e2e · ▸ windows · ✓ 14 others`.

## Stuck on a decision

> **Status ping** · Paused before `migrate` (step 3 of 4)
>
> `✓ backup → ✓ dry run → ‖ migrate → · verify`
>
> **Ask** · 14 accounts share an email. **Keep newest** deletes 14 rows; **stop and send list** changes nothing.

## The awkward ones

| Situation | Do this |
|---|---|
| Nothing changed | One line. “Still waiting on `windows`, queued 12 min, no output yet. Nothing needed from you.” |
| You can't see the live state | “Last seen at 14:02, `migrate` running. I can't see the deploy log. Check the deploy log. [Deploy run]” |
| The reader told you the state | Say “per your message”. Don't tick it as observed. |
| It may be hung | Say how long since the last output and what is normal, then what you'll do and when. |
| A step was skipped or retried | Name it. `↷ smoke (skipped)` is not `✓ smoke`. |
| Total unknown | Give the count and no bar. “312 done, total unknown.” |
| The total grew | Say so, or the bar will seem to go backwards. |
| No measured rate | No time estimate. |
| Step 5 of 5 is still running | Still a ping. Save “deployed” for the handoff. |
| Several pieces of work | One strip each, failing first. Past three, a small table. |
| The last piece just finished | Skip the ping and send the handoff. |
