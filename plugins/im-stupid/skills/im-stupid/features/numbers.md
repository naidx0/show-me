# Measurements

## Sub-features

Compare like-for-like latency, throughput, cost, counts or quality. Retain a guard metric when a gain could hide a regression.

## How to get to it (user POV)

Repeat the same operation with the same input, environment, cache state, warmup and sampling policy on both revisions. State whether higher or lower is better. Prefer the project's benchmark over hand timing.

## Driving it with raw samples

Preconditions: comparable observations with units. Keep raw samples and the exact command. For a median, use `python3 "$SKILL/scripts/compare.py" runs.csv ms` with a header of `build,ms` and one measurement per row, tagged old or new. Replace ms with the actual column. The command prints Markdown and never edits the CSV.

For one measure, lead with the comparison in a sentence. Example: “Local median fell from 200 to 160 ms (−40 ms, −20%, three runs per version).” Use a table when several values need to be compared together. The helper prints a table for these local observations.

| Median | Before (n=3) | After (n=3) | Change | Relative |
|---|---:|---:|---:|---:|
| ms | 200 | 160 | -40 | -20.0% |

## Gotchas

Use the requested statistic. For p95 use the benchmark's percentile method and enough observations. Change is after minus before. Divide by a positive baseline for relative percent. For rates distinguish percentage points from percent. Show missing cells as unavailable and withhold the delta. Flag single samples, noise, different workloads and regressions. A local sample cannot establish a production gain.
