# Show Me examples

The Cloud Connect reply is illustrative. Use links to the actual request and checks when applying it. The Save and performance examples use local fixtures.

## Merged cloud connection

| Finish | Why |
|---|---|
| **Merged** · Settings now lists the workspace you connected. Production rollout is pending. | Requested in the Cloud Connect setup ticket. Add workspace linking in Settings and keep the linked workspace visible after reload. |

```mermaid
flowchart TD
    A[Settings] -->|Connect workspace| B{Cloud sign-in}
    B -->|Approve| C[Settings shows linked workspace]
    B -->|Cancel| D[Settings shows no new connection]
```

- **Staging checks passed**
  - Approve → reload → same workspace listed.
  - Cancel → returned to Settings with no new workspace.
- **Production smoke check pending**
  - Rollout hasn't started.

**Next** · After rollout, connect one test workspace in production and verify that it survives a reload.

## UI interaction

| Finish | Why |
|---|---|
| **Implemented locally** · Save now stands out and confirms your click. | Demo prompt asked for a more visible Save button and feedback on click. |

[Matched Before and After screenshots and the playable click recording.]

- **Local demo**
  - Matched screenshots show the gray button turn blue.
  - The clip shows “Saved” after the click.
  - The fixture has no storage.

**Next** · Once storage is connected, reload after editing and saving the display name. Check that the value stays.

## One measured change

| Finish | Why |
|---|---|
| **Implemented locally** · The ID filter returned the same ordered results with less work. | Benchmark prompt asked to speed up the ID filter while preserving results. |

- **Local benchmark**
  - **42.45 ms → 0.064 ms** median across 12 samples per version.
  - Same 10,000 IDs and 1,200 lookups, including set creation.
  - Order and duplicates matched.
  - Production latency remains unmeasured.
  - [Raw samples and benchmark command.]
