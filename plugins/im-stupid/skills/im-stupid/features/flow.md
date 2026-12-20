# Systems and other work

## Sub-features

Show what calls what, where data ends up and which boundary was checked. Use a sequence diagram when order matters, a state diagram for transitions, or a small flowchart for structure.

## How to get to it (user POV)

Start with the user's action or public entry point and end at the observable outcome. Trace actual names from the implementation or supplied design. Include the changed branch or failure path. For a new project show its first usable path.

## Driving it with the project harness

Preconditions: distinguish the proposal, source inspection and runtime evidence. Exercise a safe real request and read back the result where possible. Pair a bug fix with the same failing then passing example. Show only sanitized fields.

Example based on design notes alone

**Proposed search flow** · Index lookup unverified

```mermaid
flowchart LR
  A[Search] --> B[API] --> C[Cache]
  C -. miss .-> D[Index]
```

Keep the diagram small. Label unverified edges in text. Check the rendered labels and direction. In a client without Mermaid, attach a locally rendered SVG or show a short arrow path and provide the Mermaid source. Never upload private architecture to a public renderer.

For other work choose the smallest useful supplement or standalone view.

| Claim | Evidence |
|---|---|
| CLI or API behavior | Command and exit, or request and status with one changed field |
| Data migration | Source and destination counts plus duplicate and missing IDs |
| Permissions | Allowed and denied cases with the observed outcome |
| Text or configuration | Exact changed lines with sensitive values omitted |
| Decision | Two relevant trade-offs and one recommended choice |
| Incomplete work | Last working step, failing check and one way to unblock it |

## Gotchas

A cache hit leaves the miss path untested. Name the last observed boundary. Mark mocked dependencies, local runs and untested production paths. If work is design-only, say so and skip any runtime success claim.
