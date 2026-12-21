# Show Me examples

The Cloud Connect, bundle and migration replies are illustrative. The Save and performance examples use local fixtures. Use links to the actual request and checks when applying them.

## Merged cloud connection

Stored credentials change here, so it carries a **Risk / Undo** line.

| Finish | Source & Scope |
|---|---|
| **Merged** · Settings now lists the workspace you connected. Production rollout is pending. [PR] | **From:** [Cloud Connect setup ticket] · **Scope:** Linking one workspace. Unlinking is separate. |

```mermaid
flowchart TD
    A[Settings] -->|Connect workspace| B{Cloud sign-in}
    B -->|Approve| C[Settings shows linked workspace]
    B -->|Cancel| D[Settings shows no new connection]
```

| Claim | ✓ Checked | ○ Unverified |
|---|---|---|
| **Workspace linking** | Staging: approve → reload → listed; cancel → none [Staging run] | Production rollout |

**Why** · Reused the existing sign-in callback instead of adding a second one to secure.

**Risk / Undo** · A bad link could show the wrong workspace → turn off `cloud-connect`, then delete the new link rows (rehearsed on staging; revert alone leaves rows).

**Next** · After rollout, connect one test workspace in production and check that it survives a reload.

## UI interaction

A small screen change. No choice worth explaining and nothing stateful, so those lines are gone.

| Finish | Source & Scope |
|---|---|
| **Implemented locally** · Save now stands out and confirms your click. | **From:** Chat · **Scope:** Button color and click feedback. Storage isn't included. |

[Matched Before and After screenshots and the playable click recording.]

| Claim | ✓ Checked | ○ Unverified |
|---|---|---|
| **Save button** | Matched stills show gray → blue; clip shows “Saved” after click | Persistence — no storage wired |

**Next** · Once storage is connected, reload after saving a display name and verify it stays.

## One measured change

One value fell by a factor of hundreds, so a table says it better than a bar too short to see.

| Finish | Source & Scope |
|---|---|
| **Implemented locally** · The ID filter returns the same ordered results with less work. | **From:** Chat · **Scope:** Filter function only. Callers unchanged. |

| Median | Before (n=12) | After (n=12) |
|---|---:|---:|
| ms | 42.45 | 0.064 |

| Claim | ✓ Checked | ○ Unverified |
|---|---|---|
| **ID filter** | 10,000 IDs, 1,200 lookups; set build included; order & dupes match [Samples] | Production latency |

**Why** · One set built up front replaces a list scan on every lookup.

**Ask** · Open the PR now or measure on staging first? **Now** starts review sooner; **staging first** puts realistic numbers in the PR.

## Where the bundle went

Several things ranked, so it gets bars.

| Finish | Source & Scope |
|---|---|
| **No change yet** · Half the launch bundle is vendor code. | **From:** Chat · **Scope:** Measuring only. Nothing edited. |

```text
vendor    ████████████████████████  184.2 kB (50%)
editor    ████████████▌             96.5 kB (26%)
charts    █████▎                    41 kB (11%)
Other     █████▋                    44.1 kB (12%)
```

| Claim | ✓ Checked | ○ Unverified |
|---|---|---|
| **Launch bundle** | Production build, minified, uncompressed [Build report] | Which vendor packages load at launch |

**Next** · Break the vendor chunk down by package.

## Migration that stopped

It failed, so the first word says so and the card says what state things are in.

| Finish | Source & Scope |
|---|---|
| **Failed, nothing changed** · The email migration stopped on duplicate addresses. [Run] | **From:** [Login ticket] · **Scope:** Staging only. Production untouched. |

`✓ backup → ✗ migrate → · verify`

| Claim | ✓ Checked | ○ Unverified |
|---|---|---|
| **Email migration** | ✗ Rolled back; 4,812 rows before/after, same checksum | Duplicates in production |

**Risk / Undo** · Whole transaction rolls back, so rerunning is safe; drop the leftover backup table when done.

**Ask** · Merge the 14 duplicate accounts or skip them? **Merge** fixes login for all but can't be undone; **skip** leaves 14 people locked out.

## Status ping

Work still running gets a [status ping](status.md) and no card.
