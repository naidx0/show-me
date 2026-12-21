# Show Me examples

The Cloud Connect, bundle and migration replies are illustrative. The Save and performance examples use local fixtures. Use links to the actual request and checks when applying them.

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

A small screen change. No choice worth explaining and nothing stateful, so those lines are gone.

| Finish | Source & Scope |
|---|---|
| **Implemented locally** · Save now stands out and confirms your click. | **From:** Chat · **Scope:** Button color and click feedback. Saving to storage isn't included. |

[Matched Before and After screenshots and the playable click recording.]

- **Save button**
  - **Checked:** Matched screenshots show gray turn blue. The clip shows “Saved” after the click.
  - **Unverified:** Persistence. The fixture has no storage.

**Next** · Once storage is connected, reload after editing and saving the display name. Check that the value stays.

## One measured change

One value fell by a factor of hundreds, so a table says it better than a bar too short to see.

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

## Where the bundle went

Several things ranked, so it gets bars.

| Finish | Source & Scope |
|---|---|
| **No change yet** · Half the launch bundle is vendor code. | **From:** Chat · **Scope:** Measuring only. Nothing was edited. |

```text
vendor    ████████████████████████  184.2 kB (50%)
editor    ████████████▌             96.5 kB (26%)
charts    █████▎                    41 kB (11%)
Other     █████▋                    44.1 kB (12%)
```

- **Launch bundle**
  - **Checked:** Production build, minified, before compression. [Build report]
  - **Unverified:** Which vendor packages are used at launch.

**Next** · Break the vendor chunk down by package.

## Migration that stopped

It failed, so the first word says so and the card says what state things are in.

| Finish | Source & Scope |
|---|---|
| **Failed, nothing changed** · The email migration stopped on duplicate addresses. [Run] | **From:** [Login ticket] · **Scope:** Staging only. Production wasn't touched. |

`✓ backup → ✗ migrate → · verify`

- **Email migration**
  - **Checked:** The transaction rolled back. 4,812 rows before and after, same checksum.
  - **Unverified:** Whether production has the same duplicates.
- **Risk / Undo:** Rerunning is safe because it rolls back whole. The backup table is still there and can be dropped.

**Ask** · Merge the 14 duplicate accounts, or skip them and report? Merging fixes login for everyone but can't be undone. Skipping leaves 14 people locked out.

## Status ping

Work still running gets a [status ping](status.md) and no card.
