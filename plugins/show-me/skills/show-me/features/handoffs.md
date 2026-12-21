# Show Me examples

The Cloud Connect reply and the status ping are illustrative. Use links to the actual request and checks when applying them. The Save and performance examples use local fixtures.

## Merged cloud connection

Stored credentials change here, so it carries a Risk / Undo line.

| Finish | Source & Scope |
|---|---|
| **Merged** · Settings now lists the workspace you connected. Production rollout is pending. [PR] | **From:** [Cloud Connect setup ticket] · **Scope:** Linking one workspace. Unlinking is a separate ticket. |

```mermaid
flowchart TD
    A[Settings] -->|Connect workspace| B{Cloud sign-in}
    B -->|Approve| C[Settings shows linked workspace]
    B -->|Cancel| D[Settings shows no new connection]
```

- **Workspace linking**
  - **Why this approach:** Reused the existing sign-in callback instead of adding a second one to secure.
  - **Checked:** On staging, approve → reload → same workspace listed. Cancel → no new workspace. [Staging run]
  - **Unverified:** Production. Rollout hasn't started.
- **Risk / Undo:** A bad link could show the wrong workspace. Turn off the `cloud-connect` flag, then delete the new link rows. A revert alone leaves them. Rehearsed on staging.

**Next** · After rollout, connect one test workspace in production and verify that it survives a reload.

## UI interaction

A small screen change, so there is no Risk / Undo line.

| Finish | Source & Scope |
|---|---|
| **Implemented locally** · Save now stands out and confirms your click. | **From:** Chat · **Scope:** Button color and click feedback. Saving to storage isn't included. |

[Matched Before and After screenshots and the playable click recording.]

- **Save button**
  - **Why this approach:** Text beside the button keeps the confirmation next to the click without adding a toast.
  - **Checked:** Matched screenshots show gray turn blue. The clip shows “Saved” after the click.
  - **Unverified:** Persistence. The fixture has no storage.

**Next** · Once storage is connected, reload after editing and saving the display name. Check that the value stays.

## One measured change

There is a real choice to make, so it ends with Ask.

| Finish | Source & Scope |
|---|---|
| **Implemented locally** · The ID filter returns the same ordered results with less work. | **From:** Chat · **Scope:** The filter function only. Callers are unchanged. |

| Median | Before (n=12) | After (n=12) |
|---|---:|---:|
| ms | 42.45 | 0.064 |

- **ID filter**
  - **Why this approach:** One set built up front replaces a list scan on every lookup.
  - **Checked:** Same 10,000 IDs and 1,200 lookups, set creation included. Order and duplicates matched. [Raw samples and command]
  - **Unverified:** Production latency.

**Ask** · Open the PR now or measure on staging first? Now starts review sooner. Staging first puts realistic numbers in the PR.

## Status ping

Work is still running, so there is no table.

> **Status ping:** Fixed the lint failure and pushed. Two of three CI jobs are green, Windows is still running.
