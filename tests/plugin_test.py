"""Check both marketplace paths and run the hook from a path with spaces."""
import json
import os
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
                    self.assertNotRegex(context, r"(?:^|\. )(?:Result|Scope|Proof|Next):")
                    table = context.index("Finish and Source & Scope")
                    visual = context.index("strongest visual")
                    self.assertLess(table, visual)
                    self.assertIn("Bold the actual outcome", context)
                    for part in ("**From:**", "chat, ticket, CI run, or Inferred", "**Scope:**"):
                        self.assertIn(part, context[table:visual])
                    self.assertIn("If no visual fits, go straight to proof bullets.", context)
                    self.assertIn("parent bullet", context)
                    self.assertIn("indented sub-bullets", context)
                    order = [context.index(part) for part in (
                        "strongest visual", "**Why this approach**", "**Checked**", "**Unverified**",
                        "**Risk / Undo**", "**Next**", "**Ask**")]
                    self.assertEqual(order, sorted(order))
                    self.assertLess(context.index("**Status ping:**"), table)
                    self.assertIn("never invent one", context)
                    self.assertIn("Skip section headings", context)
                    self.assertIn("only for stateful or high-impact work, saying what could break", context)

    def test_examples_follow_the_card(self):
        skill = ROOT / "plugins/show-me/skills/show-me"
        examples = (skill / "features/handoffs.md").read_text().split("\n## ")[1:]
        cards = [text for text in examples if "| Finish |" in text]
        pings = [text for text in examples if "| Finish |" not in text]
        self.assertTrue(cards)
        self.assertTrue(pings)
        readme = (ROOT / "README.md").read_text()
        cards.append(readme.split("## What it looks like")[1].split("Migrations, deployments")[0])
        for text in cards:
            with self.subTest(text.splitlines()[0]):
                parts = ["| Finish | Source & Scope |", "**From:**", "**Scope:**",
                         "  - **Why this approach:**", "  - **Checked:**", "  - **Unverified:**"]
                order = [text.index(part) for part in parts]
                self.assertEqual(order, sorted(order))
                endings = [line for line in text.splitlines() if line.startswith(("**Next**", "**Ask**"))]
                self.assertEqual(len(endings), 1)
                self.assertEqual(text.strip().splitlines()[-1], endings[0])
        risky = [text.splitlines()[0] for text in cards if "**Risk / Undo:**" in text]
        self.assertEqual(risky, ["Merged cloud connection"])
        for text in pings:
            self.assertIn("**Status ping:**", text)
            self.assertNotIn("|", text)
        for path in [ROOT / "README.md", ROOT / "INSTALL.md", *(ROOT / "plugins").rglob("*.md")]:
            self.assertNotRegex(path.read_text(), r"Finish (?:\||/) Why")


if __name__ == "__main__":
    unittest.main()
