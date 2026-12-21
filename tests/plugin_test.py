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
                    table = context.index("Finish and Why")
                    visual = context.index("strongest visual")
                    self.assertLess(table, visual)
                    self.assertIn("Bold the actual outcome", context)
                    self.assertIn("prompt, issue, or plan", context[table:visual])
                    self.assertIn("inferred scope", context[table:visual])
                    self.assertIn("If no visual fits, go straight to proof bullets.", context)
                    self.assertIn("parent bullet", context)
                    self.assertIn("indented sub-bullets", context)
                    self.assertGreater(context.index("**Next**"), visual)


if __name__ == "__main__":
    unittest.main()
