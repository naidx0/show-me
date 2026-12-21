# Numbers

## Pick the form

Ask what the reader needs to see. Often it isn't a chart.

| The numbers are | Show | Command |
|---|---|---|
| One value, before and after | A sentence. “Bundle fell from 380 to 366 kB (−3.7%).” | |
| Before and after, 5+ runs a side | Table with range, plus a chart of every run | `chart.py compare runs.csv ms --better lower` |
| Before and after, fewer runs | The table alone, called a rough check | same |
| Several things ranked | Bars from zero, largest first | `chart.py bars sizes.csv chunk kB` |
| Parts of one whole | The same bars with percentages | add `--share` |
| Change over time, 5+ points | Line or sparkline | `chart.py trend days.csv day ms` |
| Progress, or use of a budget | Meter | `chart.py meter 365.8 380 kB` |
| A win that could hide a loss | Both numbers in one table | |
| Different units | A table, or one chart each. Never two scales on one chart. | |
| Pass or fail | Say it | |

Run `python3 "$SKILL/scripts/chart.py" --help` for the options. Every kind prints Markdown with text bars that read in any chat. `compare`, `bars` and `trend` also take `--svg new-file.svg --title "What it shows"` for an image that follows light and dark mode. If this chat has its own chart card, give it the same data. Look at an image before you send it.

`runs.csv` has `build,ms`, one run per row, tagged `old` or `new`. The others take one label column and one value column.

## Get comparable numbers

Use the same input, machine, cache state, warmup and sampling on both sides. Prefer the project's benchmark over hand timing. Keep the raw runs and the exact command. Say what bounds the result if you know.

## Say it honestly

- **Lead with the takeaway in words.** The chart backs it up.
- **Show the spread.** If each median sits inside the other side's range, there's no clear change. The helper says so.
- **Show the tail.** The helper charts the slow end beside the median, and p95 with 20+ runs a side. A better median with a worse tail is a trade, not a win. Never chart the medians alone.
- **Bold a regression**, including one in a number nobody asked about.
- **2% → 4% is +2 points**, or double. Don't write “+2%”.
- **From zero there's no percentage.** “0 → 5 errors” is the whole story.
- **Bars start at zero.** A line may not, so say where its scale starts.
- **Leave gaps as gaps.** Don't join a line across missing data or fill in a cell.
- **Local runs aren't production.** Put that under Unverified.
- Never draw a chart from numbers you estimated.
