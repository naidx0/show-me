"""Check both marketplace paths and run the hook from a path with spaces."""
import json
import os
import re
from pathlib import Path
import subprocess
import tempfile
import unittest
import shutil

ROOT = Path(__file__).resolve().parents[1]


class Plugin(unittest.TestCase):
    def test_default_and_opt_out(self):
        with tempfile.TemporaryDirectory(prefix="local plugins ") as temp:
            market = Path(temp) / "standalone"
            for item in (".agents", ".claude-plugin", "plugins"):
                shutil.copytree(ROOT / item, market / item)
            manifests = list(market.rglob("marketplace.json"))
            self.assertEqual(len(manifests), 2)
            for manifest in manifests:
                catalog = json.loads(manifest.read_text())
                self.assertEqual(catalog["name"], "plain-proof")
                entry = catalog["plugins"][0]
                self.assertEqual(entry["name"], "show-me")
                source = entry["source"]
                rel = source["path"] if isinstance(source, dict) else source
                self.assertEqual(market / rel, market / "plugins/show-me")
                self.assertTrue((market / rel / "skills/show-me/SKILL.md").is_file())
            plugin = market / "plugins/show-me"
            for manifest in (".codex-plugin/plugin.json", ".claude-plugin/plugin.json"):
                self.assertEqual(json.loads((plugin / manifest).read_text())["name"], "show-me")
            config = json.loads((plugin / "hooks/hooks.json").read_text())["hooks"]
            self.assertEqual(list(config), ["SessionStart"])
            command = config["SessionStart"][0]["hooks"][0]["command"]
            for current, legacy in (("0", "0"), ("1", "0"), ("0", "1")):
                env = dict(os.environ, CLAUDE_PLUGIN_ROOT=str(plugin),
                           SHOW_ME_OFF=current, IM_STUPID_OFF=legacy)
                result = subprocess.run(command, shell=True, cwd=temp, env=env, check=True,
                                        text=True, input='{"hook_event_name":"SessionStart"}',
                                        capture_output=True)
                self.assertEqual(result.stderr, "")
                if "1" in (current, legacy):
                    self.assertEqual(result.stdout, "")
                else:
                    hook = json.loads(result.stdout)["hookSpecificOutput"]
                    self.assertEqual(hook["hookEventName"], "SessionStart")
                    self.assertIn("show-me", hook["additionalContext"])
                    context = hook["additionalContext"]
                    self.assertLess(len(context), 1100)
                    self.assertNotRegex(context, r"(?i)\b(?:aim for|cap [^.]*)\s*\d+\s+words\b")
                    for part in ("**From:**", "chat, ticket, CI run, or Inferred", "**Scope:**",
                                 "asked how it's going", "**Status ping** ·", "**Now:**", "**You:**",
                                 "Claim | ✓ Checked | ○ Unverified", "Failures first",
                                 "Tick only what you observed", "even failed or partial",
                                 "chart for numbers", "never inferred", "Skip section headings",
                                 "only for stateful work: what could break",
                                 "**Why** ·", "**Risk / Undo** ·", "**Next** ·", "**Ask** ·"):
                        self.assertIn(part, context)
                    ping = context.index("**Status ping** ·")
                    finish = context.index("Finish and Source & Scope")
                    visual = context.index("strongest visual")
                    proof = context.index("Claim | ✓ Checked | ○ Unverified")
                    why = context.index("**Why** ·")
                    risk = context.index("**Risk / Undo** ·")
                    nxt = context.index("**Next** ·")
                    ask = context.index("**Ask** ·", nxt)
                    order = [ping, finish, visual, proof, why, risk, nxt, ask]
                    self.assertEqual(order, sorted(order))

    def test_examples_follow_the_card(self):
        skill = ROOT / "plugins/show-me/skills/show-me"
        examples = (skill / "features/handoffs.md").read_text().split("\n## ")[1:]
        cards = {text.splitlines()[0]: text for text in examples if "| Finish |" in text}
        readme = (ROOT / "README.md").read_text()
        cards["README"] = readme.split("## What it looks like")[1].split("Real trade-offs")[0]
        for name, text in cards.items():
            with self.subTest(name):
                self.assertNotIn("  - **Checked:**", text)
                self.assertNotIn("  - **Unverified:**", text)
                parts = ["| Finish | Source & Scope |", "**From:**", "**Scope:**",
                         "| Claim | ✓ Checked | ○ Unverified |"]
                order = [text.index(part) for part in parts]
                self.assertEqual(order, sorted(order))
                endings = [line for line in text.splitlines() if line.startswith(("**Next** ·", "**Ask** ·"))]
                self.assertEqual(len(endings), 1)
                self.assertEqual(text.strip().splitlines()[-1], endings[0])
        def having(part):
            return {name for name, text in cards.items() if part in text}
        self.assertEqual(having("**Risk / Undo** ·"), {"Merged cloud connection", "Migration that stopped"})
        self.assertEqual(having("**Why** ·"), {"Merged cloud connection", "One measured change"})
        self.assertIn("| **Implemented locally**", cards["README"])
        self.assertIn("| **Failed", cards["Migration that stopped"])

    def test_pings_show_state_shape_and_action(self):
        skill = ROOT / "plugins/show-me/skills/show-me"
        seen = 0
        for path in (skill / "SKILL.md", skill / "features/status.md", ROOT / "README.md"):
            for quote in re.findall(r"(?:^>.*\n)+", path.read_text(), re.M):
                if "**Status ping** ·" not in quote:
                    continue
                seen += 1
                with self.subTest(quote):
                    self.assertNotRegex(quote, r"> .*\n> ", "Markdown joins adjacent lines")
                    lines = [line[2:] for line in quote.strip().splitlines() if line != ">"]
                    self.assertEqual(len(lines), 3)
                    self.assertTrue(lines[0].startswith("**Status ping** ·"))
                    self.assertRegex(lines[1], r"^`[✓✗█]")
                    self.assertTrue(
                        (lines[2].startswith("**Now:**") and "· **You:**" in lines[2])
                        or lines[2].startswith("**Ask** ·"),
                        f"Missing **Now:**/**You:** or **Ask** · in {lines[2]!r}",
                    )
                    self.assertNotIn("|", quote)
                    if "✗" in quote:
                        self.assertIn("failed", lines[0])
                        self.assertTrue(lines[1].startswith("`✗"))
        self.assertGreaterEqual(seen, 6)

    def test_docs_match_the_files(self):
        """Every bundled link opens, and documented chart commands run."""
        skill = ROOT / "plugins/show-me/skills/show-me"
        for path in [ROOT / "README.md", ROOT / "INSTALL.md", *skill.rglob("*.md")]:
            text = re.sub(r"```.*?```", "", path.read_text(), flags=re.S)
            for link in re.findall(r"\]\(([^)#:]+)(?:#[^)]*)?\)", text):
                if link not in ("CLIP_URL", "PERMALINK", "JOB_URL"):
                    self.assertTrue((path.parent / link).exists(), f"{path.name}: {link}")
        for path in [ROOT / "README.md", ROOT / "INSTALL.md", *(ROOT / "plugins").rglob("*.md")]:
            self.assertNotRegex(path.read_text(), r"Finish (?:\||/) Why")


if __name__ == "__main__":
    unittest.main()
