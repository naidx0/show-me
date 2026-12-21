# Status pings

Send one when the state changes, when something fails, or when asked. Each needs the state, its shape, and whether the reader must act. These are illustrations. Use what you observed.

## Ordered steps

> **Status ping:** Deploying `a1b2c3d`, step 3 of 5
>
> `✓ build → ✓ migrate → ▸ rollout → · smoke → · promote`
>
> Waiting on the rollout health check. Nothing needed from you.

## Countable work

Run `python3 "$SKILL/scripts/chart.py" meter 312 480 items` for the bar.

> **Status ping:** Backfilling orders
>
> `█████████████░░░░░░░` 312 / 480 items (65%)
>
> No errors. About 14 minutes left at the rate so far. Nothing needed from you.

## Parallel jobs with a failure

The failure leads. Don't wait for the slow jobs before saying so.

> **Status ping:** `e2e` failed, one job still running
>
> `✗ e2e · ✓ lint · ✓ unit · ▸ windows`
>
> Checkout timed out at the login redirect. I'm reproducing it locally now. [Job]

Past six jobs, count the green ones and name the rest: `✗ e2e · ▸ windows · ✓ 14 others`.

## Stuck on a decision

> **Status ping:** Paused before `migrate`, 2 of 4 steps done
>
> `✓ backup → ✓ dry run → ‖ migrate → · verify`
>
> **Ask** · 14 accounts share an email. Keep the newest, or stop and send you the list? Keeping the newest deletes 14 rows. Stopping changes nothing.

## The awkward ones

| Situation | Do this |
|---|---|
| Nothing changed | One line. “Still waiting on `windows`, queued 12 minutes, no output yet.” |
| You can't see the live state | “Last seen at 14:02, `migrate` running. I can't see the deploy log. [Deploy run]” |
| The reader told you the state | Say “per your message”. Don't tick it as observed. |
| It may be hung | Say how long since the last output and what is normal, then what you'll do and when. |
| A step was skipped or retried | Name it. `↷ smoke (skipped)` is not `✓ smoke`. |
| Total unknown | Give the count and no bar. “312 done, total unknown.” |
| The total grew | Say so, or the bar will seem to go backwards. |
| No measured rate | No time estimate. |
| Step 5 of 5 is still running | Still a ping. Save “deployed” for the handoff. |
| Several pieces of work | One strip each, failing first. Past three, a small table. |
| The last piece just finished | Skip the ping and send the handoff. |
