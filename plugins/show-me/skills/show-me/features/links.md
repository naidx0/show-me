# Put proof where a reviewer can use it

## The short reply

In a full handoff these links go in the Finish cell and the ✓ Checked column. For a one-line answer, put the strongest proof under one plain headline. When a PR exists, link its number and state. Add the most relevant run and a precise reviewer starting point. Prefer one to three links in view. Put secondary reports, logs and reproduction steps behind a descriptive disclosure or linked report. Omit missing links. Keep a missing check visible.

**Example from a public project** · GitHub CLI now explains how to free a subscription slot.

[PR #15377](https://github.com/cli/cli/pull/15377) · [Ubuntu build](https://github.com/cli/cli/actions/runs/50097258582/job/154459105678) · [Regression case](https://github.com/cli/cli/blob/c2b9994ea0890499a638674bb732392dd9dc9791/pkg/cmd/event/subscription/create/create_test.go#L135-L139)

This is an illustration only. Never reuse these links in another task.

## Pick the destination

| What a reader needs | Link directly to | Check before sending |
|---|---|---|
| Why this matters | Issue or acceptance criterion | The specific requirement matches. Use a neutral reference unless closure is intended. |
| What changed | Existing PR, exact commit or comparison of two fixed revisions | Distinguish open, draft, merged and deployed. Describe dirty or unpushed work as local. |
| Where to review | File at full SHA with line range, or exact review thread | Open the lines on the tested revision. Use the old SHA for removed lines. |
| Whether it works | Exact job, step, failing test or trace span | Check the revision, attempt, conclusion, platform and relevant assertion. Name pending, skipped, canceled or stale results. |
| What it looks like | Inline pair or short clip with a descriptive full-size link | Check playback and access. Label prototype, fixture, preview or live. |
| Where to try it | Specific preview route or release asset | Verify the build identity and whether sign-in is required. A moving preview may change. |
| What went live | Deployment record plus a smoke check for that environment | Verify the running version. A merge alone cannot establish rollout. |
| How to reproduce | Exact command and versioned test fixture, sample file or report | Use stable redacted evidence. Mark time-limited artifacts and give a durable fallback. |

## GitHub lookup

Use existing repository tools or the bundled read-only helper. It uses Python 3 and authenticated GitHub CLI access to GitHub.com. It prints Markdown locally. No publishing, PR creation, updates or uploads. Use it only for an in-scope repository. For other hosts, use their native permanent links.

From the project directory, with SKILL set to this skill's folder, inspect available jobs. Supply a canonical PR URL instead of relying on branch detection when the target is ambiguous.

```sh
python3 "$SKILL/scripts/pr_links.py" --list-jobs
```

For a clean tested checkout, substitute the exact check name and relevant file from the PR. Omit optional arguments you do not need.

```sh
python3 "$SKILL/scripts/pr_links.py" --expect "$(git rev-parse HEAD)" \
  --job "unit" --source "src/export_test.py:40-47"
```

The helper checks the selected Actions job against the PR head and confirms that the requested text range exists. Read the assertion and run output yourself. A job on a synthetic merge commit may legitimately differ. Identify it separately with its tested SHA. If a job is missing, ambiguous or stale, disclose the gap. Never silently substitute another green check.

## Drafting a PR body

Read the whole base-to-head diff and commits. Lead with the user-visible outcome and reason. In the PR itself skip the self-link. Group independent claims into rows, use real destinations and omit unused fields.

```markdown
**Outcome in the user's words**

| Change | Observed result | Proof |
|---|---|---|
| Affected behavior | Before → after | [Watch the action](CLIP_URL) |
| Regression guard | Matching input, actual result | [Test lines](PERMALINK) · [Job](JOB_URL) |

Still unverified — name the affected environment or path.
Review first — link the highest-risk decision.

<details>
<summary>Reproduce on the tested revision</summary>

Revision, environment, command, exit code and sanitized inputs.

</details>
```

Replace every placeholder before presenting a draft. Keep failures outside the disclosure. No PR yet? Give a local result with the short commit ID and a working attachment. Never manufacture a remote link from a local hash. Do not publish without explicit authorization.

## Link hygiene

Open destinations before sharing. Check access for the intended audience when possible. Label unknown access or sign-in requirements. Use stable host links. Never paste signed download URLs, credentials, private trace payloads, localhost URLs or machine paths into a remote review. For expiring files prefer the parent run plus reproducible steps. When sharing is unavailable, keep the proof local and say so.

[GitHub file permalinks](https://docs.github.com/en/repositories/working-with-files/using-files/getting-permanent-links-to-files) · [Workflow artifact access](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/download-workflow-artifacts)
