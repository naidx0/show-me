# Systems and other work

## Sub-features

Show what calls what, where data ends up and which boundary was checked. Use a sequence diagram when order matters, a state diagram for transitions, or a small flowchart for structure.

## How to get to it (user POV)

Start with the user's action or public entry point and end at the observable outcome. Trace actual names from the implementation or supplied design. Include the changed branch or failure path. For a new project show its first usable path.

## Driving it with the project harness

Preconditions: distinguish the proposal, source inspection and runtime evidence. Exercise a safe real request and read back the result where possible. Pair a bug fix with the same failing then passing example. Show only sanitized fields.

Example based on design notes alone

**Proposed search flow**

```mermaid
flowchart LR
  A[Search] -->|Query| B[API]
  B -->|Look up query| C{Cached?}
  C -->|Hit| D[Return cached results]
  C -->|Miss| E[Query index]
  E -->|Matches| F[Return fresh results]
```

A cache miss would go to the index and return fresh results. A hit would return the cached response. To verify the miss branch, run an uncached query and check the returned results against the index.

Keep the diagram small. Use edge labels for the action, data or decision. Explain the changed branch and its verification gap in prose. Check the rendered labels and direction. Where Mermaid shows up as code, attach a locally rendered image or write a short arrow path such as `Search → API → cache miss → index`. Don't paste the source. Never upload private architecture to a public renderer.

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
