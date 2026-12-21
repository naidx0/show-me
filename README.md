# Show Me

**See what your agent changed and check it for yourself.**

Show Me gives Codex, Claude Code, and other agents a format for handing back finished work. You get the outcome, where the request came from, and something you can inspect: a screenshot, a recording, a chart, a diagram, or the exact check.

[Install](#install) · [See more examples](plugins/show-me/skills/show-me/features/handoffs.md) · [Read the skill](plugins/show-me/skills/show-me/SKILL.md)

## What it looks like

| Finish | Source & Scope |
|---|---|
| **Save now shows “Saved” when clicked.** | **From:** Chat · **Scope:** Button color and click feedback. Storage isn't included. |

| Before | After |
|---|---|
| ![Profile settings with a gray Save button](docs/before-light.png) | ![The same profile settings with a blue Save button](docs/after-light.png) |

- **Save button**
  - **Checked:** Clicking Save in a local browser displayed “Saved” beside the button.
  - **Unverified:** Persistence. The demo has no storage.

**Next** · Once storage is wired up, save a new name and check that it survives a reload.

Migrations, deployments and other stateful work also get a **Risk / Undo** line with the way back. If you need to decide something, the last line is one **Ask**.

### While it's still running

> **Status ping:** `e2e` failed, one job still running
>
> `✗ e2e · ✓ lint · ✓ unit · ▸ windows`
>
> Checkout timed out at the login redirect. I'm reproducing it locally now.

Failures come first. A step gets a tick only if the agent saw it pass.

### When there are numbers

![Dot chart of 12 page loads before and 12 after. The median falls from 211 to 162 ms.](docs/chart.svg)

Every dot is one run, so you can see the spread behind the median. This one uses [sample data](docs/sample-runs.csv). In a plain terminal the same command prints text bars:

```text
Median   Before  █████████████████████▊    211 ms
         After   ████████████████▊         162 ms
Highest  Before  ████████████████████████  232 ms
         After   ███████████████████▏      185 ms
```

With too few runs it skips the chart and says so. If the two sides overlap too much, it tells the agent not to claim a win.

## Install

Give your agent this prompt:

> Install Show Me from https://github.com/naidx0/show-me. Follow INSTALL.md for this host and run the smoke test. Tell me whether I need to review the startup hook.

Or run the commands for your host. Both plugin installs use Node.js.

<details>
<summary><strong>Codex</strong></summary>

```sh
codex plugin marketplace add naidx0/show-me
codex plugin add show-me@plain-proof
```

Invoke it with `$show-me:show-me`. For automatic handoffs, review the SessionStart hook in `/hooks` and start a fresh session.

</details>

<details>
<summary><strong>Claude Code</strong></summary>

```sh
claude plugin marketplace add naidx0/show-me
claude plugin install show-me@plain-proof
```

Start a fresh session and invoke `/show-me:show-me`. Check `/hooks` if the default handoff doesn't show up.

</details>

[Cursor, OpenCode, and standalone setup](INSTALL.md#other-agents-and-skill-only-installs) · [Updating from I'm Stupid](INSTALL.md) · [Smoke test](INSTALL.md#smoke-test)

## Give it a task

Ask normally. Name the evidence you want before the agent starts, so it can capture a real baseline.

> Fix the mobile layout on the settings page. Show before and after with the same viewport and data, then link the regression check.

| If you want to know… | Ask to see… |
|---|---|
| What changed on screen? | Same screen, same state, before and after. |
| Does the interaction work? | A short clip of the action and result. For a save, check again after reload. |
| How much faster is it? | A chart of every run, before and after, on the same workload. |
| What takes up the space or time? | Ranked bars, largest first. |
| Where does the request go? | A small diagram with labeled arrows and a check for the changed path. |
| What did this PR verify? | The PR, the CI job for its revision, and the exact regression test. |

[19 ways to capture proof](plugins/show-me/skills/show-me/features/changes.md) · [PR link guide and template](plugins/show-me/skills/show-me/features/links.md)

The [startup hook](plugins/show-me/hooks/start.cjs) passes fixed instructions to the agent. Your agent uses its existing tools and permissions to collect evidence. Ordinary questions keep their usual format.
